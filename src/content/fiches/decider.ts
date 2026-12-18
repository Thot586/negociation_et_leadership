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
      'Avant d’en discuter, chacun écrit son avis et ses raisons. Les avis différents restent visibles. Sans cela, un groupe parle surtout de ce que tous savent déjà.',
    court: 'Chacun écrit son avis avant de parler.',
    preuve: 'C',
    sources: ['lu-2012', 'schulz-hardt-2006'],
  },
  {
    id: 'seul-a-savoir',
    texte:
      'Faire dire ce que chacun est seul à savoir : « Qu’est-ce que toi seul sais, sur ce patient ? » Partager ces informations va avec de meilleures décisions.',
    court: '« Qu’est-ce que toi seul sais ? »',
    preuve: 'A',
    sources: ['lu-2012', 'mesmer-magnus-2009'],
  },
  {
    id: 'dernier',
    texte:
      'Le responsable donne son avis en dernier. Un avis du chef, donné tôt, pèse sur celui des autres. Dans une méta-analyse, un responsable directif rend la cohésion nuisible à la décision.',
    court: 'Le responsable parle en dernier.',
    preuve: 'C',
    sources: ['mullen-1994'],
  },
  {
    id: 'deleguer',
    texte:
      'Déléguer le résultat, et laisser la méthode : « Le but, c’est ceci. Tu choisis comment. Préviens-moi si la date bouge. » Donner de l’autonomie va avec plus de performance et de créativité.',
    court: 'Confier le but, laisser la méthode.',
    preuve: 'A',
    sources: ['lee-willis-tian-2018'],
  },
  {
    id: 'desaccord',
    texte:
      'Garder un vrai désaccord sur la table. Les groupes dont les avis de départ divergent trouvent plus souvent la bonne solution, même quand aucun avis de départ n’était juste.',
    court: 'Garder un vrai désaccord.',
    preuve: 'B',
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
      'Une méta-analyse réunit 65 études. Les groupes parlent beaucoup plus de ce que tous savent que de ce qu’un seul sait. Quand l’information est répartie entre les membres, ils trouvent huit fois moins souvent la bonne solution.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant, pendant, après la décision',
    puces: [puce('ecrire-avant'), puce('seul-a-savoir'), puce('dernier'), puce('deleguer')],
    etapes: 4,
    notes:
      'Premier geste : chacun écrit son avis avant de parler. Deuxième : demander à chacun ce qu’il est seul à savoir. Troisième : le responsable parle en dernier. Ces deux gestes, écrire avant et parler en dernier, prolongent les résultats des études : ils n’ont pas été testés seuls. Quatrième : déléguer le but, et laisser la méthode. Une méta-analyse de 105 échantillons soutient ce dernier geste.',
  },
  {
    id: 'seul-a-savoir',
    gabarit: 'schema',
    titre: 'Ce que chacun est seul à savoir',
    media: { type: 'illustration', ref: 'seul-a-savoir' },
    notes:
      'Cas fictif. Au staff, faut-il laisser sortir le patient du lit 7 samedi ? Tous savent qu’il va mieux. Inès sait qu’il dort mal, Malo qu’il sera seul, Rose qu’une prise de sang est prévue lundi. En discussion libre, ces trois faits restent tus. Avec des avis écrits et la question « qu’est-ce que toi seul sais ? », ils sortent : la sortie est reportée à mardi.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('desaccord'), 'Le conflit entre personnes nuit. Le conflit sur la tâche aussi, en moyenne.'],
    etapes: 2,
    notes:
      'Gardez un vrai désaccord : des groupes aux avis de départ différents trouvent plus souvent la bonne solution. Mais ne cherchez pas le conflit pour lui-même. Une méta-analyse montre que le conflit sur la tâche va aussi avec une moins bonne performance. Il nuit moins quand il reste séparé du conflit entre personnes.',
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
      'Cas fictif. Sam confie à Léo la refonte de la page de paiement. Première version : Sam dicte chaque étape et vérifie tous les jours. Léo attend les consignes, et le projet prend une semaine de retard. Seconde version : Sam donne le but et la date, laisse la méthode, et demande à être prévenu si la date bouge. Léo propose une solution plus simple, livrée la veille.',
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
    idee: ['Un groupe parle surtout de ce que tous savent.', 'Faire dire ce que chacun est seul à savoir, puis confier le but.'],
    gestes,
  },
  illustration: {
    id: 'seul-a-savoir',
    src: 'art/seul-a-savoir.svg',
    alt: 'Cas fictif : au staff, le patient du lit 7 peut-il sortir samedi ? Tous savent qu’il va mieux et qu’il veut sortir. Inès seule sait qu’il dort mal depuis deux nuits. Malo seul sait qu’il sera seul tout le week-end. Rose seule sait qu’une prise de sang est prévue lundi. En discussion libre, la discussion tourne autour de ce que tous savent : sortie samedi. Avec des avis écrits, puis la question « Qu’est-ce que toi seul sais ? », les trois faits sortent : sortie mardi, après la prise de sang. Quand l’information est répartie, les groupes trouvent huit fois moins souvent la bonne solution, d’après une méta-analyse de 65 études.',
    legende: 'Cas fictif. Lu et coll., 2012.',
    conclusion: 'Ce que chacun est seul à savoir change la décision, à condition de le dire.',
  },
  lecture: [
    {
      id: 'profil-cache',
      titre: 'Ce que le groupe ne dit pas',
      resume: 'Huit fois moins de bonnes solutions quand l’information est répartie.',
      lines: [
        'Une [[meta-analyse]] réunit 65 études et plus de 3 000 groupes.',
        'Chaque membre reçoit une partie de l’information. La bonne solution demande de tout mettre en commun.',
        'Les groupes parlent beaucoup plus de ce que tous savent que de ce qu’un seul sait.',
        'Ils trouvent huit fois moins souvent la bonne solution qu’un groupe qui a toute l’information.',
        'Une autre méta-analyse réunit 72 études.',
        'Partager l’information va avec une meilleure performance de l’équipe.',
        'Une discussion structurée et la coopération favorisent ce partage.',
        'Ces études viennent surtout du laboratoire.',
      ],
      sources: ['lu-2012', 'mesmer-magnus-2009'],
    },
    {
      id: 'desaccord',
      titre: 'Un vrai désaccord aide',
      resume: 'Des avis de départ différents trouvent mieux.',
      vitesse: 'complet',
      lines: [
        'Une expérience a réuni 135 groupes de trois personnes, pour choisir un candidat.',
        'Quand tous les membres préféraient au départ le même mauvais candidat, presque aucun groupe n’a trouvé le bon.',
        'Quand les avis de départ différaient, les groupes ont trouvé nettement plus souvent.',
        'Même quand aucun avis de départ n’était juste.',
        'La discussion était plus riche, et moins orientée.',
        'Écrire son avis avant la discussion garde ces différences visibles.',
      ],
      sources: ['schulz-hardt-2006'],
    },
    {
      id: 'conflit',
      titre: 'Désaccord, conflit et cohésion',
      resume: 'Le conflit nuit en moyenne. La cohésion, seulement dans certains cas.',
      vitesse: 'complet',
      lines: [
        'Une idée répandue dit qu’un conflit sur la tâche rend l’équipe meilleure.',
        'Une méta-analyse dit l’inverse.',
        'Le conflit entre personnes et le conflit sur la tâche vont tous deux avec une moins bonne performance.',
        'Le conflit sur la tâche nuit moins quand il reste séparé du conflit entre personnes.',
        'Une autre méta-analyse porte sur la cohésion des groupes.',
        'En moyenne, la cohésion ne change pas la qualité des décisions.',
        'Elle nuit avec un responsable directif.',
        'En pratique : un désaccord sur les faits, oui. Une dispute entre personnes, non.',
      ],
      sources: ['de-dreu-weingart-2003', 'mullen-1994'],
    },
    {
      id: 'deleguer',
      titre: 'Déléguer le but',
      resume: 'L’autonomie va avec plus de performance.',
      lines: [
        'Une [[meta-analyse]] réunit 105 échantillons.',
        'Un responsable qui donne de l’autonomie va avec plus de performance.',
        'Aussi avec plus d’entraide et de créativité, seul ou en équipe.',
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
        'Au staff, l’équipe décide si le patient du lit 7 peut sortir samedi.',
        'Tous savent qu’il va mieux, et qu’il veut sortir.',
        'Inès, Malo et Rose savent chacun une chose que les autres ignorent.',
      ],
      maladroit: {
        lines: ['Le médecin : « Il va mieux, je pense qu’il peut sortir. Tout le monde est d’accord ? »', 'Personne ne contredit.'],
        suite: ['Le patient sort samedi.', 'Seul, sans sommeil, il revient aux urgences dimanche.'],
      },
      reussi: {
        lines: [
          'Le médecin : « Chacun écrit son avis, et une raison. »',
          '« Ensuite : qu’est-ce que toi seul sais, sur ce patient ? »',
          'Inès : il dort mal. Malo : il sera seul. Rose : une prise de sang est prévue lundi.',
          'Le médecin donne son avis en dernier.',
        ],
        suite: ['La sortie est reportée à mardi, après la prise de sang.', 'Sa sœur est revenue : il n’est pas seul.'],
      },
      debrief: [
        'L’avis du médecin, donné en premier, a fermé la discussion.',
        'Les trois faits utiles n’étaient connus que d’une personne chacun.',
        'Écrire avant, puis poser la question, les a fait sortir.',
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
        'Un but clair, une date, une règle pour prévenir : Léo a pu décider.',
        'La méthode de Léo était meilleure que celle prévue par Sam.',
      ],
    },
    {
      id: 'vacances',
      contexte: 'famille',
      titre: 'Les vacances d’été',
      situation: [
        'Jo, son conjoint et Lou, 16 ans, choisissent les dates des vacances.',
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
