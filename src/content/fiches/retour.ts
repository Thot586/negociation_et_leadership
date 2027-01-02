import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 16, diriger : donner et recevoir un retour.
 *
 * Sources : Kluger et DeNisi (1996), méta-analyse lue pendant la recherche (recherche/03) ;
 * Yeager et coll. (2014), résumé PubMed lu le 18 décembre 2026 ; Stone et Heen (2014), livre de praticiens,
 * compte rendu lu. Yeager porte sur des adolescents : pour des adultes, c'est une extension, notée C.
 */

const gestes: Geste[] = [
  {
    id: 'fait',
    texte:
      'Décrire le fait et son effet sur le travail. « La date du suivi manque dans 3 dossiers. » Selon une méta-analyse, centrer le retour sur la personne aiderait moins.',
    court: 'Un fait et son effet, sur le travail.',
    preuve: 'C',
    sources: ['kluger-denisi-1996'],
  },
  {
    id: 'exigence',
    texte:
      'Exprimer exigence et confiance. « J’attends beaucoup de ce travail. Je sais que tu peux y arriver. » Avec ce message, davantage de collégiens ont révisé leur texte. Leurs textes étaient meilleurs. L’effet était surtout net chez des élèves d’une minorité. À dire seulement si c’est vrai.',
    court: '« J’attends beaucoup, et tu peux y arriver. »',
    preuve: 'C',
    sources: ['yeager-2014'],
  },
  {
    id: 'recevoir',
    texte:
      'Recevoir un retour : repérer ce qui bloque l’écoute. Le fond : « C’est faux. » La relation : « Qui es-tu pour me dire ça ? » L’identité : « Je suis nul. »',
    court: 'Ce qui bloque : le fond, la relation, l’identité.',
    preuve: 'D',
    sources: ['stone-heen-2014'],
  },
  {
    id: 'raison',
    texte:
      'Pour une décision défavorable, l’expliquer. Une explication améliore la réaction de l’autre. Surtout quand la cause vient de l’extérieur.',
    court: 'Une décision défavorable : l’expliquer.',
    preuve: 'A',
    sources: ['shaw-2003'],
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
    titre: 'Donner et recevoir un retour',
    puces: ['Diriger.'],
    notes:
      'Un retour sur le travail peut aider, ou nuire. Le retour attire-t-il l’attention sur le travail ou sur la personne ? Cette distinction compte.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Un retour peut nuire',
    puces: ['Plus d’un tiers des retours font baisser la performance.', 'Viser le travail, et dire sa confiance.'],
    etapes: 2,
    notes:
      'Une méta-analyse réunit 607 résultats. En moyenne, un retour améliore la performance. Mais plus d’un tiers des retours la font baisser. Selon les auteurs, cela arrive si le retour vise la personne.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Donner, puis recevoir',
    puces: [puce('fait'), puce('exigence'), puce('recevoir')],
    etapes: 3,
    notes:
      'Premier geste : décrire un fait et son effet sur le travail. Deuxième : dire l’exigence et la confiance, si c’est vrai. Avec ce message, davantage de collégiens ont révisé leur texte. L’effet était particulièrement marqué chez les élèves issus d’une minorité. Pour des adultes, c’est une extension. Troisièmement, identifier ce qui empêche d’écouter un retour. Est-ce le contenu, la relation ou mon identité ? C’est un avis de praticiens.',
  },
  {
    id: 'deux-retours',
    gabarit: 'schema',
    titre: 'Deux retours sur le même oubli',
    media: { type: 'illustration', ref: 'deux-retours' },
    notes:
      'Cas fictif. Dans trois dossiers de Rose, interne, la date du suivi manque. Première façon. La cheffe juge la personne : « Tu es vraiment désorganisée. » Rose se défend, et l’oubli continue. Seconde façon. La cheffe décrit le fait, exprime sa confiance et explore l’obstacle. Rose explique : elle ne trouve pas les créneaux. Les dossiers suivants sont complets.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('raison'), 'Un retour centré sur la personne aide moins.'],
    etapes: 2,
    notes:
      'Pour annoncer une décision défavorable, expliquez-la. Une méta-analyse de 54 échantillons relie explication et meilleure réaction. L’effet apparaît surtout quand la cause est extérieure. Kluger et DeNisi proposent une explication. Un retour centré sur la personne aide moins.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'L’exposé de Lou',
    puces: [
      '« Tu ne fais jamais d’effort. »',
      'Lou ferme l’ordinateur.',
      '« Il manque les sources. J’attends beaucoup de cet exposé. »',
      'Lou ajoute les sources dimanche.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Lou, 16 ans, montre à Alix un exposé à rendre lundi. Le plan est bon, les sources manquent. Première version : Alix juge l’effort de Lou, et Lou abandonne. Cette fois, Alix explique les réussites et les lacunes. Alix exprime ensuite sa confiance. Lou ajoute les sources.',
  },
  {
    id: 'video-retour',
    gabarit: 'video',
    titre: 'Un retour sur le travail, pas à pas',
    media: { type: 'video', ref: 'dossiers-de-sortie' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, la cheffe juge la personne : « Tu es vraiment désorganisée. » Rose se défend. Décrire le fait et son effet, puis exprimer exigence et confiance. Demander ce qui bloque et proposer une aide concrète. Ici, l’équipe partage son agenda. Les dossiers suivants sont complets. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Un fait, et son effet sur le travail.',
      'Dire l’exigence, et la confiance.',
      'Repérer ce qui bloque l’écoute.',
      '« Tu es… »',
      '« Toujours », « jamais ».',
      'Se justifier tout de suite.',
    ],
    notes:
      'À faire : décrire un fait et son effet sur le travail. Dire l’exigence et la confiance. En recevant, repérer ce qui bloque l’écoute. À éviter : les jugements sur la personne, qui commencent par « Tu es ». Les mots « toujours » et « jamais ». Se justifier dès la première phrase.',
  },
];

export const ficheRetour: Fiche = {
  id: 'donner-et-recevoir-un-retour',
  titre: 'Donner et recevoir un retour',
  court: 'Un retour',
  volet: 'leadership',
  phase: 'leadership',
  essentiel: {
    idee: ['Un retour sur le travail, avec exigence et confiance, aide.', 'Un jugement sur la personne peut nuire.'],
    gestes,
  },
  illustration: {
    id: 'deux-retours',
    src: 'scenes/dossiers.webp',
    titre: 'Deux retours sur le même oubli',
    contexte: 'La date du suivi manque dans trois dossiers de Rose, interne.',
    alt: 'Rose, interne, est assise au bureau devant l’agenda affiché à l’écran. Assise près d’elle, la cheffe montre l’agenda et lui parle calmement. Le message : parler du travail, et dire sa confiance.',
    autre: {
      titre: 'Sur la personne',
      echange: [
        { geste: 'La cheffe juge', mots: '« Tu es vraiment désorganisée. »' },
        { geste: 'Rose se défend', mots: '« J’ai trop de patients ! »' },
      ],
      suite: 'L’oubli continue.',
    },
    titreEchange: 'Sur le travail, avec confiance',
    echange: [
      { geste: 'La cheffe décrit le fait, puis demande', mots: '« La date du suivi manque dans trois dossiers. Je sais que tu peux y arriver. Qu’est-ce qui t’en empêche ? »' },
      { geste: 'Rose explique', mots: '« Je ne trouve pas les créneaux. »' },
      { geste: 'La cheffe aide', mots: '« Je te montre l’agenda partagé. »' },
    ],
    suite: 'Les dossiers suivants sont complets.',
    repere: 'Les chercheurs étudient 607 résultats. Plus du tiers des retours font baisser la performance. Selon les auteurs, un retour qui vise la personne aide le moins.',
    legende: 'Cas fictif. Kluger et DeNisi, 1996. Yeager et coll., 2014.',
    conclusion: 'Rose a pu corriger l’oubli : la remarque visait les dossiers.',
  },
  video: {
    id: 'dossiers-de-sortie',
    src: 'videos/retour-travail.mp4',
    poster: 'videos/retour-travail.jpg',
    portrait: { src: 'videos/retour-travail-portrait.mp4', poster: 'videos/retour-travail-portrait.jpg' },
    title: 'Un retour sur le travail, avec exigence et confiance',
    // Repères recalés sur tools/art/videos/retour_travail.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : un jugement sur la personne',
        lines: [
          'Trois dossiers de sortie de Rose, interne, sont incomplets. La date du suivi manque.',
          'La cheffe de clinique : « Tu es vraiment désorganisée. »',
          'Rose se sent jugée, et se défend : « J’ai trop de patients ! »',
        ],
      },
      {
        t: 19.5,
        label: 'Un fait',
        title: 'Étape 1 : un fait et son effet',
        lines: ['La cheffe : « Dans trois dossiers, la date du suivi manque. Le patient ne sait pas quand revenir. »'],
      },
      {
        t: 35.2,
        label: 'Exigence',
        title: 'Étape 2 : l’exigence et la confiance',
        lines: ['« Je te le dis parce que j’attends beaucoup de tes dossiers. Je sais que tu peux y arriver. »', 'Ce message se dit seulement s’il est vrai.'],
      },
      {
        t: 53.4,
        label: 'Demander',
        title: 'Étape 3 : demander ce qui empêche',
        lines: ['« Qu’est-ce qui t’en empêche ? »', 'Rose : « Je ne trouve pas les créneaux de consultation. »'],
      },
      {
        t: 69.5,
        label: 'Aider',
        title: 'Étape 4 : chercher la solution ensemble',
        lines: ['La cheffe montre à Rose l’agenda partagé, avec un créneau libre.'],
      },
      {
        t: 78.4,
        label: 'Après',
        title: 'Après : des dossiers complets',
        lines: [
          'Les dossiers suivants ont une date de suivi.',
          'Un fait sur le travail : avis des auteurs d’une méta-analyse, niveau C. Exigence et confiance : une étude chez des collégiens, niveau C.',
          'Demander ce qui empêche, chercher ensemble : avis de praticiens.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'La prochaine fois que vous faites une remarque sur un travail.',
    etapes: [
      'Décrire un fait et son effet, sans juger la personne.',
      'Dire l’exigence et la confiance : « J’attends beaucoup, et tu peux y arriver. »',
      'Demander ce qui l’aiderait à changer.',
    ],
    bilan: 'La personne a-t-elle parlé du travail, ou s’est-elle défendue ?',
  },
  lecture: [
    {
      id: 'pas-toujours',
      titre: 'Un retour n’aide pas toujours',
      resume: 'Plus d’un tiers font baisser la performance.',
      lines: [
        'Une [[meta-analyse]] réunit 607 résultats et plus de 23 000 observations.',
        'En moyenne, un retour sur le travail améliore la performance.',
        'Mais plus d’un tiers des retours la font baisser.',
        'Les auteurs proposent une explication.',
        'Un retour qui attire l’attention sur la tâche aide.',
        'Un retour qui attire l’attention sur la personne aide moins, ou nuit.',
        'Ces études viennent surtout du laboratoire.',
      ],
      sources: ['kluger-denisi-1996'],
    },
    {
      id: 'exigence',
      titre: 'Exigence et confiance',
      resume: 'Plus de révisions, de meilleurs textes.',
      lines: [
        'Deux expériences ont été menées auprès de collégiens, aux États-Unis.',
        'Les élèves étaient répartis par tirage au sort.',
        'Un professeur rendait un texte avec des critiques.',
        'Pour certains élèves, il ajoutait deux choses.',
        'Ses exigences étaient élevées. Et il savait que l’élève pouvait les atteindre.',
        'Avec ce message, davantage d’élèves ont révisé leur texte. Les textes se sont améliorés.',
        'L’effet était surtout net chez les élèves noirs, souvent méfiants envers l’école.',
        'Il était plus faible chez les autres élèves.',
        'Une autre expérience apprend aux lycéens à interpréter ainsi les critiques.',
        'Ces études portent sur des adolescents. Pour des adultes, c’est une piste.',
      ],
      sources: ['yeager-2014'],
    },
    {
      id: 'recevoir',
      titre: 'Recevoir un retour',
      resume: 'Trois réactions qui bloquent l’écoute.',
      lines: [
        'Deux [[praticien|praticiens]] décrivent trois réactions qui bloquent l’écoute d’un retour.',
        '**Le fond** : « C’est faux. » La critique semble injuste ou mal informée.',
        '**La relation** : « Qui es-tu pour me dire ça ? » La personne compte plus que le message.',
        '**L’identité** : « Je suis nul. » Le retour touche l’image de soi.',
        'Les repérer aide à entendre ce qui reste utile.',
        'C’est un avis de praticiens, sans mesure à l’appui.',
      ],
      sources: ['stone-heen-2014'],
    },
    {
      id: 'raison',
      titre: 'Annoncer une décision défavorable',
      resume: 'L’expliquer améliore la réaction.',
      vitesse: 'complet',
      lines: [
        'Une [[meta-analyse]] réunit 54 échantillons.',
        'Une explication rend la décision plus juste aux yeux de l’autre.',
        'Elle améliore aussi sa réaction : plus de coopération, moins de représailles.',
        'L’effet est plus fort quand la décision est défavorable.',
        'Il augmente aussi quand une contrainte extérieure explique la décision. Ce peut être un budget ou une règle.',
        'La raison doit être vraie.',
      ],
      sources: ['shaw-2003'],
    },
  ],
  exemples: [
    {
      id: 'dossiers',
      contexte: 'equipe-soignante',
      titre: 'Les dossiers de sortie',
      situation: [
        'Rose, interne, rédige les dossiers de sortie du service.',
        'Dans trois dossiers, la date du rendez-vous de suivi manque.',
        'La cheffe de clinique doit lui en parler.',
      ],
      maladroit: {
        lines: ['La cheffe : « Tu es vraiment désorganisée. »'],
        suite: ['Rose se sent jugée, et se défend : « J’ai trop de patients ! »', 'Les dossiers suivants ont le même oubli.'],
      },
      reussi: {
        lines: [
          'La cheffe : « Dans trois dossiers, la date du suivi manque. Le patient ne sait pas quand revenir. »',
          '« Je te le dis parce que j’attends beaucoup de tes dossiers. Je sais que tu peux y arriver. »',
          '« Qu’est-ce qui t’en empêche ? »',
          'Rose : « Je ne trouve pas les créneaux de consultation. »',
          'La cheffe lui montre l’agenda partagé.',
        ],
        suite: ['Les dossiers suivants sont complets.'],
      },
      debrief: [
        '« Désorganisée » visait la personne : Rose a défendu son image.',
        'Le fait, et son effet sur le patient, visaient le travail.',
        'La question a fait apparaître la vraie cause : un accès qui manquait.',
      ],
    },
    {
      id: 'ecran',
      contexte: 'patients',
      titre: 'La critique d’un patient',
      situation: [
        'En fin de consultation, un patient dit au psychiatre :',
        '« Vous ne m’écoutez jamais. Vous regardez votre écran. »',
      ],
      maladroit: {
        lines: ['Le psychiatre : « J’ai beaucoup de patients, je fais de mon mieux. »'],
        suite: ['Le patient se tait.', 'Il ne vient pas au rendez-vous suivant.'],
      },
      reussi: {
        lines: [
          'Le psychiatre sent la piqûre : la critique touche son image de soignant.',
          'Il répond : « C’est vrai, je regardais l’écran. Qu’auriez-vous voulu me dire ? »',
          'Le patient parle d’un effet du traitement qu’il n’avait pas osé dire.',
          'Le psychiatre tourne l’écran, et prend ses notes à la fin.',
        ],
        suite: ['Le traitement est ajusté avec le patient.', 'Il revient au rendez-vous suivant.'],
      },
      debrief: [
        'La critique touchait l’identité de soignant. La première réponse défendait cette image.',
        'L’écran était un fait. Le « jamais » était exagéré.',
        'Retenir le fait a ouvert la discussion.',
      ],
    },
    {
      id: 'expose',
      contexte: 'famille',
      titre: 'L’exposé de Lou',
      situation: ['Lou, 16 ans, montre à Alix un exposé à rendre lundi.', 'Le plan est bon. Les sources manquent.'],
      maladroit: {
        lines: ['Alix : « Tu ne fais jamais d’effort. »'],
        suite: ['Lou ferme l’ordinateur : « Laisse tomber. »', 'L’exposé est rendu sans sources.'],
      },
      reussi: {
        lines: [
          'Alix : « Ton plan est clair. Il manque les sources : le professeur ne pourra pas vérifier. »',
          '« J’attends beaucoup de cet exposé. Je sais que tu peux bien le terminer. »',
          'Lou : « Je ne sais pas comment les écrire. »',
          'Alix lui montre un exemple.',
        ],
        suite: ['Lou ajoute les sources dimanche.'],
      },
      debrief: [
        '« Jamais d’effort » visait Lou : Lou a abandonné.',
        'Lou a poursuivi son travail. Alix a souligné les réussites, les lacunes et sa confiance.',
        'Ce geste vient d’études menées avec des adolescents.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Pour donner un retour',
        faire: ['Un fait, et son effet sur le travail.', 'Dire l’exigence, et la confiance.'],
        eviter: ['Un jugement sur la personne : « Tu es… »', '« Toujours », « jamais ».'],
      },
      {
        situation: 'Pour recevoir un retour',
        faire: ['Repérer ce qui bloque : le fond, la relation, l’identité.', 'Chercher ce qui reste utile.'],
        eviter: ['Se justifier dès la première phrase.', 'Rejeter tout le message à cause du ton.'],
      },
      {
        situation: 'Pour une décision défavorable',
        faire: ['L’expliquer, avec une raison vraie.'],
        eviter: ['Annoncer sans expliquer.'],
      },
    ],
  },
  diapos,
};
