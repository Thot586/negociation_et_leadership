import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 14, après : débriefer et réparer.
 *
 * Sources ouvertes le 18 décembre 2026 (PubMed) : Tannenbaum et Cerasoli (2013), 46 échantillons, 2 136 personnes ;
 * Fehr, Gelfand et Nag (2010), 175 études, 26 006 personnes (correction publiée en 2011).
 * Loewenstein, Thompson et Gentner (1999) : résumé lu, recherche/01. Galinsky et coll. (2002), Schweitzer et coll. (2006),
 * Curhan et coll. (2009) : déjà vérifiées.
 * Le carnet de débriefing reste sur l'appareil du lecteur : aucune donnée n'est envoyée.
 */

const gestes: Geste[] = [
  {
    id: 'debrief',
    texte:
      'Après une négociation importante, prendre quelques minutes pour débriefer. Qu’est-ce qui a marché ? Qu’est-ce que je change la prochaine fois ? Pour des tâches de travail, un débriefing améliore la performance d’environ 20 à 25 % en moyenne. En négociation, c’est une extension.',
    court: 'Débriefer : ce qui a marché, ce que je change.',
    preuve: 'C',
    sources: ['tannenbaum-2013'],
  },
  {
    id: 'juger',
    texte:
      'Juger l’accord face à votre seuil, puis face à votre but. Centré sur le but seul, un bon accord peut décevoir.',
    court: 'Juger l’accord face au seuil, puis au but.',
    preuve: 'C',
    sources: ['galinsky-mussweiler-medvec-2002'],
  },
  {
    id: 'reparer',
    texte:
      'Si la relation est abîmée, revenir vers l’autre et reconnaître le tort précis. L’excuse va de pair avec le pardon.',
    court: 'Revenir, reconnaître le tort précis.',
    preuve: 'A',
    sources: ['fehr-2010'],
  },
  {
    id: 'promettre',
    texte:
      'Dire ce qui va changer, puis le faire. Une promesse de changer accélère le retour de la confiance.',
    court: 'Dire ce qui change, puis le faire.',
    preuve: 'C',
    sources: ['schweitzer-2006'],
  },
  {
    id: 'equipe',
    texte:
      'En équipe, un débriefing guidé : une personne anime, quelques questions, un objectif pour la suite. L’animation et la structure semblent renforcer l’effet.',
    court: 'En équipe : un animateur, des questions, un objectif.',
    preuve: 'B',
    sources: ['tannenbaum-2013'],
    vitesse: 'complet',
  },
  {
    id: 'comparer',
    texte:
      'Comparer deux négociations vécues, pour en tirer une règle commune. Avec des cas écrits, comparer deux cas aide plus que les étudier un par un.',
    court: 'Comparer deux cas, en tirer une règle.',
    preuve: 'C',
    sources: ['loewenstein-1999'],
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
    titre: 'Débriefer et réparer',
    puces: ['Après la négociation.'],
    notes:
      'La négociation ne s’arrête pas à l’accord. Quelques minutes de retour font progresser. Et une relation abîmée se répare mieux tôt.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Apprendre de chaque négociation',
    puces: ['Débriefer une tâche : environ 20 à 25 % de mieux.', 'Une relation abîmée se répare tôt.'],
    etapes: 2,
    notes:
      'Une méta-analyse réunit 46 échantillons, plus de 2 000 personnes. En moyenne, un débriefing améliore la performance d’environ 20 à 25 %. L’effet est proche en équipe et seul, en simulation et en situation réelle, en médecine et ailleurs. Ces études portent sur des tâches de travail : pour la négociation, c’est une extension.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Après la rencontre',
    puces: [puce('debrief'), puce('juger'), puce('reparer'), puce('promettre')],
    etapes: 4,
    notes:
      'Premier geste : débriefer, quelques minutes. Deuxième : juger l’accord face à votre seuil, puis à votre but. Troisième : si la relation est abîmée, revenir vers l’autre et reconnaître le tort précis. Une méta-analyse de 175 études montre que l’excuse va de pair avec le pardon. Quatrième : dire ce qui va changer, puis le faire.',
  },
  {
    id: 'trois-questions',
    gabarit: 'schema',
    titre: 'Trois questions pour débriefer',
    media: { type: 'illustration', ref: 'debriefing' },
    notes:
      'Trois questions suffisent. Qu’est-ce qui a marché ? Qu’est-ce que je change la prochaine fois ? Qu’est-ce que je garde comme règle ? La troisième garde la leçon pour la prochaine fois.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('equipe'), puce('comparer')],
    etapes: 2,
    notes:
      'En équipe, un débriefing guidé, avec une personne qui anime, semble plus efficace. Et comparer deux négociations vécues aide à tirer une règle qui servira ailleurs. Dans deux expériences, comparer deux cas a beaucoup plus aidé que les étudier un par un.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Après la dispute',
    puces: [
      'Jo a haussé le ton, hier soir.',
      '« Tu sais bien que j’étais fatigué. »',
      '« J’ai haussé le ton. Ce n’était pas juste. »',
      '« La prochaine fois, je demande une pause. »',
    ],
    etapes: 4,
    notes:
      'Cas fictif. La veille, Jo a haussé le ton pendant une discussion de couple. Première version : Jo s’excuse avec un « mais », et la dispute repart. Seconde version : Jo reconnaît le tort précis, sans se justifier, et dit ce qui changera. La discussion peut reprendre.',
  },
  {
    id: 'video-reunion',
    gabarit: 'video',
    titre: 'Dix minutes de retour, pas à pas',
    media: { type: 'video', ref: 'reunion-tendue' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, la cadre passe à autre chose après une réunion tendue, et la tension revient. Puis quatre étapes. Dix minutes de retour, ce qui a marché et ce qui change. Laisser dire ce qui a blessé. Reconnaître le tort précis, sans « mais ». Dire ce qui change, puis le faire. La réunion suivante commence par les chiffres et dure moitié moins. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Débriefer, même cinq minutes.',
      'Reconnaître le tort précis.',
      'Dire ce qui change, puis le faire.',
      'Passer à autre chose sans rien noter.',
      'Une excuse avec un « mais ».',
      'Promettre sans changer.',
    ],
    notes:
      'À faire : débriefer, même cinq minutes. Reconnaître le tort précis. Dire ce qui change, puis le faire. À éviter : passer à autre chose sans rien noter. Une excuse suivie d’un « mais ». Une promesse sans changement.',
  },
];

export const ficheDebriefer: Fiche = {
  id: 'debriefer-et-reparer',
  titre: 'Débriefer et réparer',
  court: 'Débriefer',
  volet: 'negociation',
  phase: 'apres',
  outils: ['carnet'],
  essentiel: {
    idee: ['Quelques minutes de débriefing font progresser.', 'Une relation abîmée se répare tôt : reconnaître, puis changer.'],
    gestes,
  },
  illustration: {
    id: 'debriefing',
    titre: 'Trois questions pour débriefer, juste après',
    contexte: 'Quelques minutes, seul ou en équipe, après chaque négociation importante.',
    liste: {
      numerotee: true,
      lignes: [
        { texte: ['Qu’est-ce qui a marché ?'] },
        { texte: ['Qu’est-ce que je change la prochaine fois ?'] },
        { texte: ['Quelle règle je garde ?'], note: 'La troisième question garde la leçon pour la prochaine fois.' },
      ],
    },
    repere: 'En moyenne, environ 20 à 25\u00a0% de mieux après un débriefing. Seul ou en équipe, en médecine et ailleurs. Tâches de travail, hors négociation.',
    legende: 'Tannenbaum et Cerasoli, 2013 : 46 échantillons, 2\u00a0136 personnes.',
    conclusion: 'Trois questions, quelques minutes, après chaque négociation importante.',
  },
  histoire: {
    munich: 'En 2022 : un manque d’éclaircissement reconnu, une demande de pardon du président, une commission d’historiens.',
    cuba: 'Après la crise, une ligne directe relie la Maison-Blanche et le Kremlin.',
    sources: ['bundesregierung-2022', 'state-historian-cuba'],
  },
  video: {
    id: 'reunion-tendue',
    src: 'videos/retour-reunion.mp4',
    poster: 'videos/retour-reunion.jpg',
    portrait: { src: 'videos/retour-reunion-portrait.mp4', poster: 'videos/retour-reunion-portrait.jpg' },
    title: 'Après une réunion tendue, dix minutes de retour',
    // Repères recalés sur tools/art/videos/retour_reunion.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : passer à autre chose',
        lines: [
          'Une réunion d’équipe sur les effectifs de l’été s’est mal passée. Le ton est monté.',
          'La cadre : « C’est réglé, passons à autre chose. »',
          'À la réunion suivante, la même tension revient.',
        ],
      },
      {
        t: 12.5,
        label: 'Dix minutes',
        title: 'Étape 1 : prendre dix minutes de retour',
        lines: [
          'Le lendemain, la cadre propose dix minutes de retour : « Qu’est-ce qui a marché ? »',
          'Une infirmière : « L’accord sur les remplacements. » Puis : qu’est-ce qui change ?',
        ],
      },
      {
        t: 21.5,
        label: 'Écouter',
        title: 'Étape 2 : laisser dire ce qui a blessé',
        lines: ['Une infirmière : « Je me suis sentie accusée quand j’ai parlé des absences. » La cadre écoute, sans se défendre.'],
      },
      {
        t: 30,
        label: 'Le tort',
        title: 'Étape 3 : reconnaître le tort précis',
        lines: ['La cadre : « Vous vous êtes sentie accusée par ma faute. Je le regrette. » Pas de « mais » qui transformerait l’excuse en justification.'],
      },
      {
        t: 38.5,
        label: 'Changer',
        title: 'Étape 4 : dire ce qui change, puis le faire',
        lines: ['La cadre : « La prochaine fois : les chiffres d’abord, envoyés la veille. »'],
      },
      {
        t: 47,
        label: 'Après',
        title: 'Après : une réunion plus courte',
        lines: [
          'La réunion suivante commence par les chiffres, envoyés la veille. Elle dure moitié moins.',
          'Débriefer : une méta-analyse sur des tâches de travail, niveau C pour une négociation. S’excuser va de pair avec le pardon : une méta-analyse, niveau A.',
          'Dire ce qui change, puis le faire : une étude, niveau C. En équipe, un retour guidé : niveau B.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Juste après une discussion importante, en cinq minutes.',
    etapes: [
      'Noter ce qui a marché.',
      'Noter une chose à changer la prochaine fois.',
      'Comparer le résultat à son seuil, puis à son but.',
    ],
    bilan: 'Quelle règle gardez-vous pour la prochaine fois ?',
  },
  lecture: [
    {
      id: 'debrief',
      titre: 'Débriefer en quelques minutes',
      resume: 'Trois questions, juste après.',
      lines: [
        'Juste après une négociation importante, trois questions.',
        'Qu’est-ce qui a marché ?',
        'Qu’est-ce que je change la prochaine fois ?',
        'Quelle règle je garde ?',
        'Les réponses écrites serviront à la prochaine préparation.',
        '**Ce que montrent les études**',
        'Une [[meta-analyse]] réunit 46 échantillons et plus de 2 000 personnes.',
        'En moyenne, un débriefing améliore la performance d’environ 20 à 25 %.',
        'L’effet est proche en équipe et seul, en simulation et en vrai, en médecine et ailleurs.',
        'Ces études portent sur des tâches de travail. Les négociations n’y figurent pas.',
        'Un débriefing animé et structuré semble plus efficace.',
      ],
      sources: ['tannenbaum-2013'],
    },
    {
      id: 'juger',
      titre: 'Juger l’accord, sans se tromper de repère',
      resume: 'Le seuil d’abord, le but ensuite, le ressenti aussi.',
      lines: [
        'Comparé à votre but, un bon accord peut décevoir.',
        'Comparez-le d’abord à votre seuil : il est peut-être bien au-dessus.',
        'Des expériences montrent que viser son but rapporte plus, mais satisfait moins.',
        'Dans l’une d’elles, se rappeler son seuil après l’accord a remonté la satisfaction.',
        'Regardez aussi votre propre ressenti sur l’accord.',
        'Dans une étude sur des embauches, il prédit la satisfaction un an plus tard.',
        'Les chiffres obtenus n’ont pas d’effet visible.',
      ],
      sources: ['galinsky-mussweiler-medvec-2002', 'curhan-2009'],
    },
    {
      id: 'reparer',
      titre: 'Réparer une relation abîmée',
      resume: 'Reconnaître le tort précis, puis changer.',
      lines: [
        'Une négociation laisse parfois une trace : un mot dur, une promesse oubliée.',
        '**Ce que montrent les études**',
        'Une méta-analyse réunit 175 études et plus de 26 000 personnes.',
        'Le pardon va de pair avec une excuse.',
        'Il va aussi de pair avec l’empathie de la victime pour l’auteur.',
        'Plus le tort semble voulu, moins le pardon vient.',
        'Ces liens sont des corrélations : ils ne prouvent pas qu’une excuse cause le pardon.',
        'Une promesse de changer accélère le retour de la confiance, dans une expérience.',
        'Dans cette même expérience, l’excuse n’a pas eu d’effet visible.',
        '**En pratique**',
        'Revenir tôt. Nommer le tort précis : « J’ai haussé le ton. »',
        'Sans « mais » : l’explication viendra plus tard, si l’autre la demande.',
        'Dire ce qui change, puis le faire.',
        'Ces gestes pratiques n’ont pas été mesurés un par un.',
      ],
      sources: ['fehr-2010', 'schweitzer-2006'],
    },
    {
      id: 'comparer',
      titre: 'Apprendre en comparant deux cas',
      resume: 'Deux négociations côte à côte, une règle commune.',
      vitesse: 'complet',
      lines: [
        'Une négociation seule apprend peu : chaque situation semble unique.',
        'Comparer deux négociations fait apparaître ce qu’elles partagent.',
        'Dans deux expériences, des étudiants comparent deux cas qui utilisent la même idée.',
        'Ils appliquent ensuite cette idée bien plus souvent que ceux qui les ont lus un par un.',
        'En pratique : relisez deux débriefings, et cherchez la règle commune.',
      ],
      sources: ['loewenstein-1999'],
    },
  ],
  exemples: [
    {
      id: 'reunion',
      contexte: 'equipe-soignante',
      titre: 'Après la réunion tendue',
      situation: [
        'Une réunion d’équipe sur les effectifs de l’été s’est mal passée.',
        'Le ton est monté entre deux infirmières et la cadre.',
        'Un accord a été trouvé, mais tout le monde repart tendu.',
      ],
      maladroit: {
        lines: ['La cadre se dit : « C’est réglé, passons à autre chose. »'],
        suite: ['À la réunion suivante, la même tension revient.', 'Personne ne sait ce qui l’a provoquée.'],
      },
      reussi: {
        lines: [
          'Le lendemain, la cadre propose dix minutes de retour.',
          '« Qu’est-ce qui a marché ? » L’accord sur les remplacements.',
          '« Qu’est-ce qui change, la prochaine fois ? » Envoyer les chiffres avant la réunion.',
          'Une infirmière : « Je me suis sentie accusée quand j’ai parlé des absences. »',
          'La cadre : « Vous vous êtes sentie accusée par ma faute. Je le regrette. La prochaine fois, je présente les chiffres d’abord. »',
        ],
        suite: ['La réunion suivante commence par les chiffres, envoyés la veille.', 'Elle dure moitié moins.'],
      },
      debrief: [
        'Passer à autre chose laissait la tension intacte.',
        'Dix minutes de retour ont fait apparaître la cause.',
        'Un changement précis a été proposé, puis tenu.',
      ],
    },
    {
      id: 'dispute',
      contexte: 'famille',
      titre: 'Après la dispute',
      situation: ['La veille, Jo a haussé le ton pendant une discussion sur les vacances.', 'Son conjoint est resté froid toute la soirée.'],
      maladroit: {
        lines: ['Jo : « Désolé pour hier, mais tu sais bien que j’étais fatigué. »'],
        suite: ['Le conjoint : « Donc c’est ma faute ? »', 'La dispute repart.'],
      },
      reussi: {
        lines: [
          'Jo : « Hier, j’ai haussé le ton. Ce n’était pas juste. »',
          '« La prochaine fois que je suis trop fatigué, je demande une pause. »',
          'Le conjoint : « D’accord. Moi aussi, j’ai insisté au mauvais moment. »',
        ],
        suite: ['Ils reprennent la discussion le week-end, au calme.', 'Quelques semaines plus tard, Jo demande une pause, et la tient.'],
      },
      debrief: [
        'Le « mais » a transformé l’excuse en justification.',
        'Nommer le tort précis a permis à l’autre d’en reconnaître une part.',
        'La promesse a compté parce qu’elle a été tenue.',
      ],
    },
    {
      id: 'refus',
      contexte: 'recherche',
      titre: 'Après un refus',
      situation: [
        'Kim a négocié un partenariat avec une entreprise. L’entreprise a refusé.',
        'Kim pense que la proposition était bonne.',
      ],
      maladroit: {
        lines: ['Kim se dit : « Ils n’ont rien compris. »', 'Kim prépare la suivante de la même façon.'],
        suite: ['Le partenariat suivant échoue pour la même raison.'],
      },
      reussi: {
        lines: [
          'Kim écrit trois lignes, le soir même.',
          'Ce qui a marché : la présentation du projet.',
          'Ce que je change : demander d’abord ce qui compte pour l’entreprise.',
          'Kim compare avec un partenariat réussi l’an dernier.',
          'La règle tirée : le partenariat réussi avait commencé par une question sur leurs priorités. Celui-ci, non.',
        ],
        suite: ['La négociation suivante commence par cette question.', 'L’entreprise accepte.'],
      },
      debrief: [
        'Accuser l’autre empêchait d’apprendre.',
        'Trois lignes, le soir même, ont gardé la leçon.',
        'Comparer deux cas a fait apparaître une règle.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Juste après',
        faire: ['Débriefer, même cinq minutes.', 'Noter une règle à garder.'],
        eviter: ['Passer à autre chose sans rien noter.', 'Accuser l’autre de tout.'],
      },
      {
        situation: 'Pour juger l’accord',
        faire: ['Le comparer à votre seuil, puis à votre but.'],
        eviter: ['Le juger sur votre seul but.'],
      },
      {
        situation: 'Si la relation est abîmée',
        faire: ['Revenir tôt, nommer le tort précis.', 'Dire ce qui change, puis le faire.'],
        eviter: ['Une excuse suivie d’un « mais ».', 'Une promesse sans changement.'],
      },
    ],
  },
  diapos,
};
