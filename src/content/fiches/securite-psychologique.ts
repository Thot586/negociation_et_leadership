import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 15, diriger : autorité, influence et sécurité psychologique.
 *
 * Sources lues pendant la recherche (recherche/03-leadership.md) : Edmondson (1999), 51 équipes ;
 * Frazier et coll. (2017), méta-analyse, 136 échantillons ; Nembhard et Edmondson (2006), 23 unités de réanimation
 * néonatale ; Owens, Johnson et Mitchell (2013), huit échantillons ; Anderson et Kilduff (2009).
 * Tous ces liens sont des corrélations : la causalité n'est pas démontrée, et c'est dit sur la page.
 * Project Aristotle (Google) : non publié dans une revue à comité de lecture, non cité.
 */

const gestes: Geste[] = [
  {
    id: 'inviter',
    texte:
      'Inviter nommément les personnes qui parlent peu. « Inès, qu’en penses-tu ? » Des études observent les équipes de soins. Elles osent davantage parler quand leur responsable les y invite.',
    court: 'Inviter nommément ceux qui parlent peu.',
    preuve: 'C',
    sources: ['nembhard-2006'],
  },
  {
    id: 'remercier',
    texte:
      'Remercier d’abord la personne qui signale une erreur ou un doute. Corriger ensuite. « Merci de le dire. Je vérifie avec toi. »',
    court: 'Remercier qui signale un doute.',
    preuve: 'C',
    sources: ['nembhard-2006'],
  },
  {
    id: 'roles',
    texte:
      'Clarifier les rôles : qui décide quoi, qui fait quoi. Une méta-analyse relie fortement rôles clairs et liberté de parole en équipe. C’est une [[correlation|corrélation]].',
    court: 'Des rôles clairs : qui décide, qui fait.',
    preuve: 'A',
    sources: ['frazier-2017'],
  },
  {
    id: 'je-peux-me-tromper',
    texte:
      'Dire ce que vous ignorez, et demander : « Je peux me tromper. Qu’est-ce que je ne vois pas ? » À dire seulement si vous le pensez.',
    court: '« Je peux me tromper. Que voyez-vous ? »',
    preuve: 'C',
    sources: ['owens-2013'],
  },
  {
    id: 'assurance',
    texte:
      'Ne pas confondre assurance et compétence. Le groupe juge les personnes dominantes plus compétentes. Leurs compétences réelles ne justifient pas toujours cette impression.',
    court: 'L’assurance n’est pas la compétence.',
    preuve: 'C',
    sources: ['anderson-kilduff-2009'],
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
    titre: 'Autorité, influence et sécurité psychologique',
    puces: ['Diriger.'],
    notes:
      'Pour apprendre, l’équipe doit pouvoir exprimer ses doutes, erreurs et idées. Le responsable a beaucoup de poids sur ce climat.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Oser parler, en équipe',
    puces: ['Une équipe où chacun ose parler apprend plus.', 'Le responsable peut le rendre possible.'],
    etapes: 2,
    notes:
      'Les chercheurs parlent de sécurité psychologique. Chacun se croit libre de prendre un risque devant l’équipe sans humiliation. Elle va de pair avec l’apprentissage et le partage d’information. Ce sont des corrélations : la cause n’est pas démontrée.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Ce que le responsable peut faire',
    puces: [puce('inviter'), puce('remercier'), puce('roles'), puce('je-peux-me-tromper')],
    etapes: 4,
    notes:
      'Premier geste : inviter nommément ceux qui parlent peu. Deuxième : remercier qui signale un doute, avant de corriger. Ces 2 gestes définissent l’inclusion par le responsable. Une étude l’examine dans 23 services de réanimation néonatale. Troisième : clarifier les rôles. Une méta-analyse regroupe 136 échantillons. Elle trouve un lien fort avec la sécurité psychologique. Quatrième : dire ce que vous ignorez.',
  },
  {
    id: 'deux-reunions',
    gabarit: 'schema',
    titre: 'Deux réunions, la même erreur possible',
    media: { type: 'illustration', ref: 'deux-reunions' },
    notes:
      'Cas fictif. Dans les deux réunions, une infirmière a un doute sur une dose. Première façon. Le médecin demande « Des questions ? Non ? » en rangeant ses papiers. Personne ne parle. Seconde façon. Il sollicite l’avis d’Inès. Qu’est-ce qui a pu lui échapper ? Elle signale la dose. Il la remercie, puis vérifie.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('assurance'), 'Lien net avec l’apprentissage, faible avec la performance mesurée.'],
    etapes: 2,
    notes:
      'Les personnes dominantes semblent souvent plus compétentes. Leur assurance peut donner une impression trompeuse. Et restez prudents sur les promesses : la sécurité psychologique va avec l’apprentissage. Son lien avec la performance mesurée objectivement est faible.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'La réunion du lundi',
    puces: [
      'Sam parle trente minutes. Personne ne pose de question.',
      'Un bug connu de Léo seul passe en production.',
      '« Léo, qu’est-ce que je ne vois pas ? »',
      'Le bug est signalé, et corrigé avant la mise en ligne.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Dans la jeune entreprise de Sam, une seule personne parle le lundi. Première version : un bug connu d’un développeur passe en production. Seconde version : Sam interroge chacun, en commençant par le plus récent. Léo signale le bug. Sam le remercie, et la mise en ligne est décalée d’un jour.',
  },
  {
    id: 'video-doute',
    gabarit: 'video',
    titre: 'Oser dire un doute, pas à pas',
    media: { type: 'video', ref: 'dose-inquiete' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, le médecin demande « Des questions ? » en partant, et Inès garde son doute. Puis quatre étapes. Inviter nommément qui parle peu. Dire ce que j’ignore. Remercier, avant de corriger. Vérifier ensemble. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Inviter ceux qui parlent peu.',
      'Remercier, puis vérifier.',
      'Clarifier les rôles.',
      '« Des questions ? » en partant.',
      'Corriger avant de remercier.',
      'Prendre l’assurance pour la compétence.',
    ],
    notes:
      'À faire : inviter ceux qui parlent peu. Remercier qui signale un doute, puis vérifier. Clarifier les rôles. À éviter : demander « des questions ? » en rangeant ses papiers. Corriger la personne avant de la remercier. Prendre l’assurance pour de la compétence.',
  },
];

export const ficheSecuritePsychologique: Fiche = {
  id: 'securite-psychologique',
  titre: 'Autorité, influence et sécurité psychologique',
  court: 'Oser parler',
  volet: 'leadership',
  phase: 'leadership',
  essentiel: {
    idee: ['Une équipe où chacun ose parler apprend plus.', 'Le responsable peut le rendre possible : inviter, remercier, clarifier les rôles.'],
    gestes,
  },
  illustration: {
    id: 'deux-reunions',
    src: 'scenes/visite.webp',
    titre: 'Deux réunions, la même erreur possible',
    contexte: 'Pendant la visite du matin, Inès, infirmière, doute d’une dose.',
    alt: 'La visite du matin, devant une chambre. Le médecin s’arrête, dossier en main, et écoute Inès, infirmière. Inès lui parle avec inquiétude, une main sur le chariot de soins. Appeler la personne par son prénom, la questionner puis la remercier.',
    autre: {
      titre: '« Des questions ? » en partant',
      echange: [
        { geste: 'Le médecin range ses papiers', mots: '« Des questions ? Non ? »' },
        { geste: 'Inès se tait' },
      ],
      suite: 'Le doute reste tu. La dose est donnée.',
    },
    titreEchange: 'Une question par le prénom, un merci',
    echange: [
      { geste: 'Le médecin demande', mots: '« Inès, qu’est-ce que je ne vois pas ? »' },
      { geste: 'Inès ose le dire', mots: '« La dose du lit\u00a04 m’inquiète. »' },
      { geste: 'Le médecin remercie, puis vérifie', mots: '« Merci de le dire. Vérifions. »' },
    ],
    suite: 'La dose est corrigée.',
    repere: 'Inviter et remercier : c’est ce que fait un responsable inclusif. L’étude porte sur 23 services de réanimation néonatale. Elle montre des [[correlation|corrélations]].',
    legende: 'Cas fictif. Nembhard et Edmondson, 2006. Frazier et coll., 2017.',
    conclusion: 'Appeler la personne par son prénom puis la remercier après sa réponse. Elle peut alors oser exprimer son doute.',
  },
  video: {
    id: 'dose-inquiete',
    src: 'videos/dose-inquiete.mp4',
    poster: 'videos/dose-inquiete.jpg',
    portrait: { src: 'videos/dose-inquiete-portrait.mp4', poster: 'videos/dose-inquiete-portrait.jpg' },
    title: 'La dose qui inquiète : oser dire un doute',
    // Repères recalés sur tools/art/videos/dose_inquiete.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : « Des questions ? » en partant',
        lines: [
          'Visite du matin. Inès, infirmière, a un doute sur une dose.',
          'Le médecin : « Des questions ? Non ? Parfait. » Il repart déjà. Inès se tait.',
          'La dose est donnée. Le patient fait un malaise.',
        ],
      },
      {
        t: 23,
        label: 'Inviter',
        title: 'Étape 1 : inviter nommément qui parle peu',
        lines: ['Le médecin : « Inès, tu connais bien ce patient. » Inès a une place pour parler.'],
      },
      {
        t: 36.1,
        label: 'Ce que j’ignore',
        title: 'Étape 2 : dire ce que j’ignore',
        lines: [
          'Le médecin : « Je peux me tromper. Qu’est-ce que je ne vois pas ? »',
          'Inès : « La dose du lit 4 m’inquiète, avec son poids. »',
        ],
      },
      {
        t: 54.8,
        label: 'Merci',
        title: 'Étape 3 : remercier, avant de corriger',
        lines: ['Le médecin : « Merci de le dire. Vérifions. » Le doute devient une aide.'],
      },
      {
        t: 65.2,
        label: 'Vérifier',
        title: 'Étape 4 : vérifier ensemble',
        lines: ['Ils relisent la prescription. La dose était calculée pour 80 kg. Le patient pèse 48 kg. La dose est corrigée.'],
      },
      {
        t: 76.5,
        label: 'Après',
        title: 'Après : le doute arrive à temps',
        lines: [
          'La semaine suivante, Malo signale un doute, sans attendre une question. Le médecin : « Merci de le dire. Je vérifie avec toi. »',
          'Une étude dans 23 services examine 2 gestes. Inviter à parler et remercier. Niveau C. Dire ce que j’ignore : des études sur les responsables humbles, niveau C. Ce sont des corrélations : la cause n’est pas démontrée.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'À votre prochaine réunion d’équipe.',
    etapes: [
      'Inviter par son prénom une personne qui parle peu.',
      'Dire : « Je peux me tromper. Que voyez-vous ? »',
      'Remercier la première personne qui signale un doute.',
    ],
    bilan: 'Qui a parlé, qui ne parlait pas d’habitude ?',
  },
  lecture: [
    {
      id: 'definition',
      titre: 'La sécurité psychologique',
      resume: 'Pouvoir prendre un risque devant l’équipe, sans être humilié.',
      lines: [
        'La [[securite-psychologique|sécurité psychologique]] est une croyance partagée dans une équipe.',
        'Chacun pense pouvoir partager doutes, erreurs et idées sans subir d’humiliation.',
        'Une étude de 51 équipes, dans une entreprise, l’a mesurée.',
        'Les équipes où chacun ose parler font plus d’efforts pour apprendre ensemble.',
        'Cet apprentissage va avec une meilleure performance d’équipe.',
      ],
      sources: ['edmondson-1999'],
    },
    {
      id: 'chiffres',
      titre: 'Ce que montrent les études, et leurs limites',
      resume: 'Un lien net avec l’apprentissage, faible avec la performance mesurée.',
      lines: [
        'Une [[meta-analyse]] réunit 136 échantillons et plus de 22 000 personnes.',
        'La sécurité psychologique va de pair avec l’apprentissage et le partage d’information.',
        'Elle va fortement avec des rôles clairs et l’entraide entre collègues.',
        'Elle va aussi avec un travail qui oblige à agir ensemble.',
        '**Les limites**',
        'Ce sont des corrélations : la cause n’est pas démontrée.',
        'Le lien avec la performance reste moyen quand chacun s’évalue lui-même.',
        'Il est faible quand la performance est mesurée objectivement.',
        'Les revues scientifiques n’ont pas publié cette étude très citée de Google. Elle ne sert donc pas de preuve ici.',
      ],
      sources: ['frazier-2017'],
    },
    {
      id: 'soins',
      titre: 'Dans un service de soins',
      resume: 'Le responsable qui invite réduit l’écart entre les métiers.',
      lines: [
        'Une étude a suivi 23 services de réanimation néonatale.',
        'L’équipe ose davantage quand le responsable sollicite et remercie les participants.',
        'L’écart entre les métiers, selon leur statut, se réduit.',
        'En pratique : inviter nommément, surtout les personnes de statut moins élevé.',
        'Puis remercier, avant de corriger.',
      ],
      sources: ['nembhard-2006'],
    },
    {
      id: 'humilite',
      titre: 'Dire ce que vous ignorez',
      resume: 'L’humilité du responsable, une piste prometteuse.',
      lines: [
        'Un responsable humble montre qu’il apprend encore.',
        'Il dit ce qu’il ignore, et reconnaît les forces des autres.',
        'En entreprise, l’humilité des responsables va avec plus de satisfaction et d’engagement.',
        'Elle va aussi avec moins de départs.',
        'Pour la performance, l’étude a surtout regardé l’humilité de chaque membre.',
        'Ce sont des corrélations : une piste à suivre, sans certitude.',
        '« Je peux me tromper. Qu’est-ce que je ne vois pas ? »',
      ],
      sources: ['owens-2013'],
    },
    {
      id: 'assurance',
      titre: 'L’assurance n’est pas la compétence',
      resume: 'Les personnes dominantes semblent plus compétentes, à tort.',
      vitesse: 'complet',
      lines: [
        'Les groupes de travail jugent les personnes dominantes plus compétentes.',
        'Même quand leur compétence réelle est la même que celle des autres.',
      ],
      sources: ['anderson-kilduff-2009'],
    },
  ],
  exemples: [
    {
      id: 'dose',
      contexte: 'equipe-soignante',
      titre: 'La dose qui inquiète',
      situation: [
        'Pendant la visite du matin, Inès, infirmière, doute d’une dose prescrite.',
        'Le médecin senior parle vite, et l’équipe est pressée.',
      ],
      maladroit: {
        lines: ['Le médecin : « Des questions ? Non ? Parfait. »', 'Il range déjà ses papiers.', 'Inès se tait.'],
        suite: ['La dose est donnée.', 'Le patient fait un malaise dans l’après-midi.'],
      },
      reussi: {
        lines: [
          'Le médecin : « Inès, tu connais bien ce patient. Qu’est-ce que je ne vois pas ? »',
          'Inès : « La dose du lit 4 m’inquiète, avec son poids. »',
          'Le médecin : « Merci de le dire. Vérifions. »',
          'La dose est corrigée.',
        ],
        suite: ['Le patient va bien.', 'La semaine suivante, un autre infirmier exprime spontanément un doute.'],
      },
      debrief: [
        '« Des questions ? » en partant ne laissait pas de place à un doute.',
        'Une question nominative a ouvert cette place.',
        'Le merci, avant la vérification, a donné envie de recommencer.',
      ],
    },
    {
      id: 'lundi',
      contexte: 'startup',
      titre: 'La réunion du lundi',
      situation: [
        'Sam dirige maintenant une jeune entreprise de huit personnes.',
        'Chaque lundi, Sam présente les priorités de la semaine.',
        'Léo, développeur arrivé il y a un mois, ne parle jamais.',
      ],
      maladroit: {
        lines: ['Sam parle trente minutes, puis : « Tout le monde est d’accord ? »', 'Silence.'],
        suite: ['Un bug que Léo connaissait passe en production.', 'Un client important est touché.'],
      },
      reussi: {
        lines: [
          'Sam : « Je vais faire un tour de table, en commençant par Léo. »',
          '« Léo, qu’est-ce que je ne vois pas ? »',
          'Léo : « Il reste un bug dans le paiement. »',
          'Sam : « Merci. Je préfère le savoir aujourd’hui. La mise en ligne attend un jour. »',
        ],
        suite: ['Le bug est corrigé avant la mise en ligne.', 'Léo propose deux idées la semaine suivante.'],
      },
      debrief: [
        'La question « tout le monde est d’accord ? » appelait un oui.',
        'Commencer par le plus récent a laissé parler celui qui savait.',
        'Le remerciement a fait de l’alerte une contribution.',
      ],
    },
    {
      id: 'comite',
      contexte: 'recherche',
      titre: 'Le comité de suivi',
      situation: [
        'Une doctorante présente son plan d’analyse à son comité.',
        'Elle pense qu’une méthode prévue par sa directrice ne convient pas.',
        'Elle n’ose pas le dire.',
      ],
      maladroit: {
        lines: ['La directrice : « La méthode est validée, avançons. »'],
        suite: ['Six mois plus tard, les analyses doivent être refaites.'],
      },
      reussi: {
        lines: [
          'La directrice : « J’ai choisi cette méthode il y a deux ans. Je peux me tromper. »',
          '« Qu’est-ce qui te pose question ? »',
          'La doctorante explique le problème, avec un exemple.',
          'La directrice : « Tu as raison. Merci. Changeons. »',
        ],
        suite: ['L’analyse est corrigée avant d’être lancée.', 'Six mois de travail sont épargnés.'],
      },
      debrief: [
        'Le statut de la directrice rendait le doute difficile à dire.',
        '« Je peux me tromper » a donné la permission de parler.',
        'Ici, reconnaître l’erreur n’a pas affaibli la directrice.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'En réunion',
        faire: ['Inviter nommément ceux qui parlent peu.', 'Commencer le tour de table par le moins ancien.'],
        eviter: ['« Des questions ? » en rangeant ses papiers.', 'Parler le premier, longtemps.'],
      },
      {
        situation: 'Quand quelqu’un signale un doute',
        faire: ['Remercier, puis vérifier ensemble.'],
        eviter: ['Corriger avant de remercier.', 'Ironiser sur le doute.'],
      },
      {
        situation: 'Pour l’équipe',
        faire: ['Clarifier qui décide quoi, et qui fait quoi.', 'Dire ce que vous ignorez.'],
        eviter: ['Prendre l’assurance pour de la compétence.', 'Promettre une hausse de la performance mesurée.'],
      },
    ],
  },
  diapos,
};
