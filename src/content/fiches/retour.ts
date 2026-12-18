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
      'Décrire un fait et son effet sur le travail : « La date du suivi manque dans trois dossiers. » Selon une méta-analyse, un retour qui vise la personne aide le moins.',
    court: 'Un fait et son effet, sur le travail.',
    preuve: 'A',
    sources: ['kluger-denisi-1996'],
  },
  {
    id: 'exigence',
    texte:
      'Dire l’exigence et la confiance : « Je te le dis parce que j’attends beaucoup de ce travail, et je sais que tu peux y arriver. » Chez des collégiens, ce retour a fait réviser plus de textes, et de meilleure qualité.',
    court: '« J’attends beaucoup, et tu peux y arriver. »',
    preuve: 'C',
    sources: ['yeager-2014'],
  },
  {
    id: 'recevoir',
    texte:
      'Recevoir un retour : comprendre avant de juger. Demander un exemple, puis : « Qu’est-ce que je pourrais changer en premier ? »',
    court: '« Que changer en premier ? »',
    preuve: 'D',
    sources: ['stone-heen-2014'],
  },
  {
    id: 'declencheurs',
    texte:
      'Repérer ce qui bloque l’écoute. Le fond : « C’est faux. » La relation : « Qui es-tu pour me dire ça ? » L’identité : « Je suis nul. » Le nommer aide à entendre le reste.',
    court: 'Ce qui bloque : le fond, la relation, l’identité.',
    preuve: 'D',
    sources: ['stone-heen-2014'],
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
      'Un retour sur le travail peut aider, ou nuire. Tout dépend de ce sur quoi il attire l’attention : le travail, ou la personne.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Un retour peut nuire',
    puces: ['Plus d’un tiers des retours font baisser la performance.', 'Viser le travail, et dire sa confiance.'],
    etapes: 2,
    notes:
      'Une méta-analyse réunit 607 résultats. En moyenne, un retour améliore la performance. Mais plus d’un tiers des retours la font baisser. Selon les auteurs, cela arrive quand le retour attire l’attention sur la personne.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Donner, puis recevoir',
    puces: [puce('fait'), puce('exigence'), puce('recevoir')],
    etapes: 3,
    notes:
      'Premier geste : décrire un fait et son effet sur le travail. Deuxième : dire l’exigence et la confiance. Chez des collégiens, cette phrase a fait réviser plus de textes. Pour des adultes, c’est une extension. Troisième, pour recevoir : comprendre avant de juger, puis demander ce qui peut changer en premier. C’est un avis de praticiens.',
  },
  {
    id: 'deux-retours',
    gabarit: 'schema',
    titre: 'Deux retours sur le même oubli',
    media: { type: 'illustration', ref: 'deux-retours' },
    notes:
      'Cas fictif. Dans trois dossiers de Rose, interne, la date du suivi manque. À gauche, la cheffe juge la personne : « Tu es vraiment désorganisée. » Rose se défend, et l’oubli continue. À droite, la cheffe décrit le fait, puis dit sa confiance. Rose explique ce qui bloque : elle ne trouve pas les créneaux. Les dossiers suivants sont complets.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('declencheurs'), 'Une décision défavorable : donner la vraie raison.'],
    etapes: 2,
    notes:
      'Quand vous recevez un retour, repérez ce qui bloque l’écoute : le fond, la relation, l’identité. Et pour annoncer une décision défavorable, donnez la vraie raison : une méta-analyse de 54 échantillons montre que l’explication améliore la réaction. Le détail est dans la fiche « Tenir sous pression ».',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'L’exposé de Lou',
    puces: [
      '« Tu ne fais jamais d’effort. »',
      'Lou ferme l’ordinateur.',
      '« Il manque les sources. Je sais que tu peux le finir bien. »',
      'Lou ajoute les sources dimanche.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Lou, 16 ans, montre à Alix un exposé à rendre lundi. Le plan est bon, les sources manquent. Première version : Alix juge l’effort de Lou, et Lou abandonne. Seconde version : Alix dit ce qui va, ce qui manque et pourquoi, puis sa confiance. Lou ajoute les sources.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Un fait, et son effet sur le travail.',
      'Dire l’exigence, et la confiance.',
      'Demander un exemple.',
      '« Tu es… »',
      '« Toujours », « jamais ».',
      'Se justifier tout de suite.',
    ],
    notes:
      'À faire : décrire un fait et son effet sur le travail. Dire l’exigence et la confiance. En recevant, demander un exemple. À éviter : les jugements sur la personne, qui commencent par « Tu es ». Les mots « toujours » et « jamais ». Se justifier dès la première phrase.',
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
    src: 'art/deux-retours.svg',
    alt: 'Cas fictif, deux retours sur le même oubli : la date du suivi manque dans trois dossiers de Rose, interne. À gauche, sur la personne : « Tu es vraiment désorganisée. » Rose se défend : « J’ai trop de patients ! » L’oubli continue. À droite, sur le travail, avec confiance : « La date du suivi manque dans trois dossiers. Je sais que tu peux y arriver. » Rose : « Je ne trouve pas les créneaux. » La cheffe lui montre l’agenda partagé. Les dossiers suivants sont complets. En bas, une barre : sur 607 résultats étudiés, plus d’un tiers des retours font baisser la performance.',
    legende: 'Cas fictif. Kluger et DeNisi, 1996. Yeager et coll., 2014.',
    conclusion: 'Un retour sur le travail se corrige. Un jugement sur la personne se défend.',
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
      resume: 'Un retour critique mieux accepté.',
      lines: [
        'Trois expériences ont été menées dans des collèges et un lycée.',
        'Les élèves étaient répartis par tirage au sort.',
        'Un professeur rendait un texte avec des critiques.',
        'Pour certains élèves, il ajoutait deux choses.',
        'Ses exigences étaient élevées. Et il savait que l’élève pouvait les atteindre.',
        'Avec ce message, plus d’élèves ont révisé leur texte, et les textes se sont améliorés.',
        'L’effet était plus fort chez les élèves qui se méfiaient de l’école.',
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
        'Ensuite : demander un exemple, et ce qui pourrait changer en premier.',
        'C’est un avis de praticiens, sans mesure à l’appui.',
      ],
      sources: ['stone-heen-2014'],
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
          '« Je te le dis parce que j’attends beaucoup de tes dossiers, et je sais que tu peux y arriver. »',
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
        'La critique touchait l’identité de soignant : la première réponse a défendu cette image.',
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
          '« Je te le dis parce que je sais que tu peux le finir bien. »',
          'Lou : « Je ne sais pas comment les écrire. »',
          'Alix lui montre un exemple.',
        ],
        suite: ['Lou ajoute les sources dimanche.'],
      },
      debrief: [
        '« Jamais d’effort » visait Lou : Lou a abandonné.',
        'Ce qui va, ce qui manque, puis la confiance ont gardé Lou dans le travail.',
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
        faire: ['Demander un exemple.', '« Qu’est-ce que je change en premier ? »'],
        eviter: ['Se justifier dès la première phrase.', 'Rejeter tout le message à cause du ton.'],
      },
      {
        situation: 'Pour une décision défavorable',
        faire: ['Donner la vraie raison.'],
        eviter: ['Annoncer sans expliquer.'],
      },
    ],
  },
  diapos,
};
