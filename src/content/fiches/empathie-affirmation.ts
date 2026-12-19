import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 5, socle commun : empathie et affirmation de soi.
 * Comprendre l'autre et tenir sa position, ensemble.
 *
 * Niveaux de preuve et chiffres : recherche/12-sources-fiches-4-5.md (fiche 5).
 * Galinsky et coll. (2008) : l'écart direct entre comprendre et ressentir n'est pas significatif ;
 * le texte le dit. « L'empathie épuise » n'est pas écrit : aucun épuisement n'a été mesuré.
 */

const gestes: Geste[] = [
  {
    id: 'comprendre',
    texte:
      'Chercher ce que l’autre veut et pourquoi, comme s’il fallait l’expliquer à sa place. Dans des [[simulation|simulations]], cela aide à trouver un accord.',
    court: 'Chercher ce que l’autre veut, et pourquoi.',
    preuve: 'B',
    sources: ['galinsky-2008', 'gilin-2013'],
  },
  {
    id: 'les-deux',
    texte:
      'Dire ce que vous avez compris. Puis, dans la même réponse, ce que vous ne pouvez pas accepter. Cette formule vient de praticiens. Une méta-analyse soutient l’idée : se soucier de l’autre aide, à condition de tenir vos objectifs.',
    court: 'Dire ce que j’ai compris, puis ma limite.',
    preuve: 'D',
    sources: ['de-dreu-2000', 'mnookin-1996'],
  },
  {
    id: 'comprendre-accepter',
    texte: 'Comprendre l’autre ne veut pas dire lui donner raison. Ce repère vient de [[praticien|praticiens]].',
    court: 'Comprendre ne veut pas dire accepter.',
    preuve: 'D',
    sources: ['mnookin-1996'],
  },
  {
    id: 'deux-questions',
    texte:
      'Séparer deux questions : « Que veut-il ? » et « Que ressent-il ? » Selon la situation, l’une aide plus que l’autre.',
    court: '« Que veut-il ? » et « Que ressent-il ? »',
    preuve: 'C',
    sources: ['gilin-2013', 'singer-klimecki-2014'],
    vitesse: 'complet',
  },
  {
    id: 'trop-ceder',
    texte:
      'Repérer quand vous cédez pour protéger le lien. Céder à tout par peur d’abîmer la relation coûte cher à celui qui cède.',
    court: 'Céder pour garder le lien : un coût.',
    preuve: 'C',
    sources: ['amanatullah-2008'],
  },
  {
    id: 'compassion',
    texte:
      'Face à la souffrance de l’autre, lui souhaiter du bien, sans partager toute sa douleur. Dans une étude, chez des femmes en laboratoire, cette [[compassion]] laisse moins d’émotions pénibles. Chez les soignants, cela reste à confirmer.',
    court: 'Souffrance de l’autre : la compassion.',
    preuve: 'C',
    sources: ['klimecki-2014', 'singer-klimecki-2014'],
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
    titre: 'Empathie et affirmation de soi',
    puces: ['Socle commun de la négociation et du leadership.'],
    notes:
      'Cette fiche porte sur deux attitudes souvent opposées : comprendre l’autre, et tenir sa position. Les praticiens comme les chercheurs conseillent de tenir les deux ensemble.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Comprendre et tenir, ensemble',
    puces: ['Comprendre ce que l’autre veut.', 'Dire ce que je ne peux pas accepter.'],
    etapes: 2,
    notes:
      'Comprendre l’autre ne vous oblige pas à céder. Une méta-analyse de 28 études le montre : se soucier de l’autre améliore l’accord pour les deux. À une condition : tenir vos objectifs.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Les gestes',
    puces: [puce('comprendre'), puce('les-deux'), puce('trop-ceder')],
    etapes: 3,
    notes:
      'Chercher ce que l’autre veut, et pourquoi : trois études de simulation, niveau B. Dire ce que vous avez compris, puis votre limite : une formule de praticiens, niveau D. Une méta-analyse de 28 études soutient l’idée de fond : se soucier de l’autre en tenant ses objectifs. Repérer quand vous cédez pour garder le lien : une série d’études d’une équipe, niveau C.',
  },
  {
    id: 'comprendre-ressentir',
    gabarit: 'schema',
    titre: 'Comprendre ou ressentir ?',
    puces: ['Écart solide : sans consigne et comprendre.'],
    media: { type: 'illustration', ref: 'comprendre-ressentir' },
    notes:
      'Une étude, en simulation de négociation. Les acheteurs reçoivent une consigne. Sans consigne, 39 % des duos concluent un accord. Avec la consigne de ressentir ce que vit le vendeur, 54 %. Avec la consigne de comprendre ce qu’il pense, 76 %. Seul ce dernier écart avec le groupe sans consigne est solide. L’écart entre ressentir et comprendre ne l’est pas.',
  },
  {
    id: 'selon-tache',
    gabarit: 'liste',
    titre: 'Selon la situation',
    puces: ['Deviner une intention : comprendre aide.', 'Jauger un lien : ressentir aide.'],
    etapes: 2,
    notes:
      'Quatre autres études de la même équipe nuancent. Pour deviner les intentions d’un adversaire, comprendre ce qu’il pense aide le plus. Pour jauger la force d’une alliance, ressentir ce que vivent les autres aide le plus. Aucune réplication par une autre équipe n’a été trouvée.',
  },
  {
    id: 'cas-budget',
    gabarit: 'cas',
    titre: 'Le budget refusé',
    puces: [
      'Partenaire : « Ce poste dépasse notre budget. »',
      'Céder tout de suite : le projet perd son pilier.',
      'Redire, puis poser sa limite.',
      'Accord : un poste à mi-temps, financé à deux.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Une université partenaire refuse de financer un poste d’ingénieur. Première version : Kim cède tout de suite pour garder le partenaire. Le projet perd sa pièce centrale. Seconde version : Kim redit la contrainte du partenaire, puis dit sa limite. Le projet ne tient pas sans ce poste. Ensemble, ils trouvent un mi-temps financé à deux.',
  },
  {
    id: 'video-budget',
    gabarit: 'video',
    titre: 'Le budget refusé, pas à pas',
    media: { type: 'video', ref: 'budget-refuse' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Kim comprend la contrainte du partenaire, et cède tout : l’outil prévu n’existe pas six mois plus tard. Puis quatre étapes. Redire ce qui a été compris, et vérifier. Dire sa limite, dans la même réponse. Demander ce qui serait possible. Construire la solution ensemble : le poste est financé à deux. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Redire, puis poser sa limite.',
      'Chercher ce que l’autre veut.',
      'Repérer quand je cède trop.',
      'Céder pour garder le lien.',
      'Jouer l’empathie pour obtenir.',
      'Comprendre, puis tout accepter.',
    ],
    notes:
      'À faire : redire ce que vous avez compris, puis dire votre limite. Chercher ce que l’autre veut, et pourquoi. Repérer quand vous cédez par peur pour la relation. À éviter : céder pour garder le lien. Jouer l’empathie sans souci réel de l’autre. Croire que comprendre oblige à tout accepter.',
  },
  {
    id: 'conclusion',
    gabarit: 'idee',
    titre: 'Les deux dans la même phrase',
    puces: ['« J’ai compris… »', '« Je ne peux pas… »', '« Cherchons… »'],
    etapes: 3,
    notes:
      'Une phrase peut tenir les deux. « J’ai compris que ce délai vous gêne. » « Je ne peux pas livrer avant mars. » « Cherchons ce qui peut avancer d’ici là. »',
  },
];

export const ficheEmpathieAffirmation: Fiche = {
  id: 'empathie-et-affirmation',
  titre: 'Empathie et affirmation de soi',
  court: 'Empathie et affirmation',
  volet: 'socle',
  phase: 'socle',
  essentiel: {
    idee: ['Comprendre l’autre et tenir votre position vont ensemble.', 'Comprendre l’autre ne veut pas dire lui donner raison.'],
    gestes,
  },
  illustrations: [
    {
      id: 'comprendre-ressentir',
      src: 'art/comprendre-ressentir.svg',
      alt: 'Graphique en barres. Vente simulée entre étudiants : part des duos qui concluent un accord. Sans consigne : 39 %. Consigne de ressentir : 54 %. Consigne de comprendre : 76 %.',
      legende: 'Galinsky et coll., 2008, étude 2.',
      conclusion: 'Seul l’écart entre « sans consigne » et « comprendre » est solide.',
    },
  ],
  video: {
    id: 'budget-refuse',
    src: 'videos/budget-refuse.mp4',
    poster: 'videos/budget-refuse.jpg',
    portrait: { src: 'videos/budget-refuse-portrait.mp4', poster: 'videos/budget-refuse-portrait.jpg' },
    title: 'Le budget refusé : comprendre, sans tout céder',
    // Repères recalés sur tools/art/videos/budget_refuse.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : comprendre, et tout céder',
        lines: [
          'Le partenaire d’un projet de recherche : « Le poste d’ingénieur dépasse notre budget. »',
          'Kim : « Je comprends tout à fait. Le projet se fera sans ingénieur. »',
          'Six mois plus tard, l’outil prévu n’existe pas.',
        ],
      },
      {
        t: 13.5,
        label: 'Redire',
        title: 'Étape 1 : redire ce que j’ai compris',
        lines: ['Kim : « Ce poste dépasse votre budget de cette année. C’est bien ça ? » Le partenaire : « Oui, notre budget est gelé jusqu’en septembre. »'],
      },
      {
        t: 22.5,
        label: 'Ma limite',
        title: 'Étape 2 : dire ma limite, dans la même réponse',
        lines: ['Kim : « Sans ingénieur, le projet ne tient pas. » Comprendre ne veut pas dire donner raison.'],
      },
      {
        t: 30.5,
        label: 'Possible',
        title: 'Étape 3 : demander ce qui serait possible',
        lines: ['Kim : « Qu’est-ce qui serait possible pour vous ? » Le partenaire : « Un mi-temps, à partir de septembre. »'],
      },
      {
        t: 39.5,
        label: 'Ensemble',
        title: 'Étape 4 : construire la solution ensemble',
        lines: ['Kim propose que son équipe finance le mi-temps jusqu’en septembre. L’université prend le relais ensuite.'],
      },
      {
        t: 48,
        label: 'Après',
        title: 'Après : l’outil est prêt à l’été',
        lines: [
          'Le poste est pourvu à mi-temps, financé à deux. L’outil est prêt à l’été.',
          'Chercher ce que l’autre veut, et pourquoi : plusieurs expériences, niveau B. Dire ce que j’ai compris, puis ma limite : avis de praticiens, niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Face à une demande que vous ne voulez pas accepter telle quelle.',
    etapes: [
      'Dire ce qui a été compris de la demande et de sa raison.',
      'Puis dire sa limite, en une phrase.',
      'Comprendre ne veut pas dire accepter : garder sa limite.',
    ],
    bilan: 'Avez-vous dit votre limite après avoir montré que vous aviez compris ?',
  },
  lecture: [
    {
      id: 'la-phrase',
      titre: 'Dire les deux dans la même réponse',
      resume: 'Ce que j’ai compris, ma limite, puis une recherche commune.',
      lines: [
        '1. Redire ce que vous avez compris.',
        '« Ce poste coûte trop cher pour votre budget de cette année. »',
        '2. Dire votre limite, sans vous excuser.',
        '« Sans ingénieur, le projet ne tient pas. »',
        '3. Ouvrir une recherche commune.',
        '« Qu’est-ce qui serait possible pour vous ? »',
        'D’après des [[praticien|praticiens]], le mot « mais » entre les deux peut effacer la première partie.',
        'Deux phrases, ou « et », évitent cet effet.',
      ],
      sources: ['mnookin-1996'],
    },
    {
      id: 'double-souci',
      titre: 'Se soucier de l’autre et tenir ses objectifs',
      resume: 'Une méta-analyse de 28 études : le souci de l’autre aide, si les objectifs tiennent.',
      lines: [
        'Une [[meta-analyse]] réunit 28 études de négociation.',
        'Quand les personnes se soucient aussi du résultat de l’autre, les disputes baissent.',
        'Elles cherchent davantage des solutions.',
        'Les accords sont meilleurs pour les deux.',
        'À une condition : chacun tient fermement à ses objectifs.',
        'Sans cette fermeté, le bénéfice disparaît.',
        'Ces études se font surtout en laboratoire.',
      ],
      sources: ['de-dreu-2000'],
    },
    {
      id: 'comprendre-ressentir',
      titre: 'Comprendre ou ressentir : ce que montrent les études',
      illustration: 'comprendre-ressentir',
      resume: 'Comprendre ce que pense l’autre aide à conclure. L’écart avec ressentir reste incertain.',
      lines: [
        'Les chercheurs distinguent deux façons de se mettre à la place de l’autre.',
        'Comprendre ce qu’il pense et veut : la [[prise-de-perspective|prise de perspective]].',
        'Ressentir ce qu’il vit : l’[[empathie]].',
        '**Trois études en simulation**',
        'Avec la consigne de comprendre, les accords sont plus nombreux.',
        'Le gain total pour les deux est aussi plus élevé.',
        'Avec la consigne de ressentir, les résultats sont entre les deux.',
        'L’écart direct entre comprendre et ressentir n’est pas solide.',
        '**Quatre autres études**',
        'Pour deviner une intention, comprendre aide le plus.',
        'Pour jauger la force d’une alliance, ressentir aide le plus.',
        '**Les limites**',
        'Ces 7 études viennent de la même équipe.',
        'Elles portent sur des étudiants, dans des simulations.',
        'Aucune réplication par une autre équipe n’a été trouvée.',
      ],
      sources: ['galinsky-2008', 'gilin-2013'],
    },
    {
      id: 'trop-ceder',
      titre: 'Céder pour protéger le lien',
      resume: 'Un coût pour celui qui cède.',
      lines: [
        'Certaines personnes s’oublient pour les autres et craignent d’abîmer la relation.',
        'En négociation, elles font de plus grandes concessions, et obtiennent moins.',
        'Quand les deux côtés ont ce trait, le gain commun baisse.',
        'La satisfaction de la relation monte alors.',
        'Ces études portent sur un trait de personnalité.',
        'Elles ne testent pas l’empathie.',
        'Repérer ce réflexe permet de choisir de céder, ou pas.',
      ],
      sources: ['amanatullah-2008'],
    },
    {
      id: 'affirmation',
      titre: 'S’affirmer : ce que disent les cliniciens',
      resume: 'Un entraînement ancien, utile en clinique, sans étude en négociation.',
      lines: [
        'L’entraînement à l’[[affirmation-de-soi|affirmation de soi]] est une méthode de thérapie ancienne.',
        'Une revue de 2018 le juge utile, surtout pour l’anxiété.',
        'Les résultats sont plus rares pour l’estime de soi, la vie de couple et la dépression.',
        'Les essais datent surtout des années 1970 à 1990.',
        'La culture et le genre y sont peu étudiés.',
        'La revue ne parle pas de négociation.',
      ],
      sources: ['speed-2018'],
      vitesse: 'complet',
    },
    {
      id: 'compassion',
      titre: 'Face à la souffrance de l’autre',
      resume: 'Partager toute la douleur pèse. Souhaiter du bien semble peser moins.',
      lines: [
        'Les chercheurs distinguent deux réactions face à la souffrance.',
        'Partager la douleur de l’autre : l’[[empathie]].',
        'Lui souhaiter du bien, avec chaleur : la [[compassion]].',
        'Dans une étude, 25 femmes suivent un entraînement à l’empathie, puis à la compassion. 28 autres font un entraînement de mémoire.',
        'Après l’entraînement à l’empathie, les vidéos de souffrance les affectent davantage.',
        'Après l’entraînement à la compassion, ce poids baisse et l’émotion positive monte.',
        'L’ordre des entraînements n’a pas été inversé.',
        'Aucun épuisement professionnel n’a été mesuré.',
        'Chez les soignants, cela reste à confirmer.',
      ],
      sources: ['klimecki-2014', 'singer-klimecki-2014'],
      vitesse: 'complet',
    },
  ],
  exemples: [
    {
      id: 'budget',
      contexte: 'recherche',
      titre: 'Le budget refusé',
      situation: [
        'Kim coordonne un projet de recherche avec une université partenaire.',
        'Le partenaire écrit : « Le poste d’ingénieur dépasse notre budget. »',
        'Sans ce poste, le projet perd sa pièce centrale.',
      ],
      maladroit: {
        lines: ['Kim répond : « Je comprends tout à fait. »', '« Le projet se fera sans ingénieur. »'],
        suite: ['Six mois plus tard, l’outil prévu n’existe pas.', 'Le financeur demande des comptes.'],
      },
      reussi: {
        lines: [
          'Kim redit : « Ce poste dépasse votre budget de cette année. C’est bien ça ? »',
          'Le partenaire : « Oui, notre budget est gelé jusqu’en septembre. »',
          'Kim : « Sans ingénieur, le projet ne tient pas. »',
          '« Qu’est-ce qui serait possible pour vous ? »',
          'Le partenaire : « Un mi-temps, à partir de septembre. »',
          'Kim propose : « Mon équipe finance le mi-temps jusqu’en septembre. »',
        ],
        suite: ['Le poste est pourvu à mi-temps, financé à deux.', 'L’outil est prêt à l’été.'],
      },
      debrief: [
        '« Je comprends » a glissé vers « j’accepte ».',
        'Redire la contrainte du partenaire a montré qu’elle avait une date de fin.',
        'Dire la limite du projet a ouvert une recherche commune.',
      ],
    },
    {
      id: 'arret',
      contexte: 'patients',
      titre: 'Un patient qui demande un arrêt de travail',
      situation: [
        'Un patient suivi pour une dépression va mieux.',
        'Il demande à son psychiatre de prolonger son arrêt de travail d’un mois.',
        'Le psychiatre pense qu’une reprise progressive est possible.',
      ],
      maladroit: {
        lines: ['Le psychiatre : « Votre état ne le justifie plus. »', '« Vous reprenez lundi. »'],
        suite: ['Le patient se sent jugé.', 'Il ne vient pas au rendez-vous suivant.'],
      },
      reussi: {
        lines: [
          'Le psychiatre : « Qu’est-ce qui vous inquiète dans la reprise ? »',
          'Le patient : « Mon chef. La dernière réunion s’est mal passée. »',
          'Le psychiatre redit : « Revoir votre chef vous fait peur. C’est bien ça ? »',
          'Le patient : « Oui. »',
          'Le psychiatre : « Je ne vais pas prolonger d’un mois. »',
          '« Je peux proposer une reprise à mi-temps, avec un rendez-vous avec le médecin du travail. »',
        ],
        suite: ['Le patient accepte.', 'Il reprend à mi-temps deux semaines plus tard.'],
      },
      debrief: [
        'Le refus sec a été vécu comme un jugement.',
        'Comprendre la peur n’a pas obligé à prolonger l’arrêt.',
        'La limite et la proposition sont venues dans la même réponse.',
      ],
    },
    {
      id: 'sortie',
      contexte: 'famille',
      titre: 'Une soirée chez un ami',
      situation: ['Lou a 16 ans.', 'Lou veut dormir chez un ami samedi.', 'Alix, son parent, ne connaît pas les parents de cet ami.'],
      maladroit: {
        lines: [
          'Alix : « Je comprends que tu en aies envie. »',
          'Lou insiste pendant une heure.',
          'Alix finit par dire oui, sans rien savoir de plus.',
        ],
        suite: ['Alix passe une mauvaise nuit.', 'Lou comprend qu’insister marche.'],
      },
      reussi: {
        lines: [
          'Alix : « Tu as envie de passer la soirée avec ton ami. »',
          '« Moi, je ne laisse pas dormir chez des gens que je n’ai jamais eus au téléphone. »',
          '« Comment faire pour que ce soit possible ? »',
          'Lou : « Tu peux appeler sa mère ce soir. »',
        ],
        suite: ['Alix appelle la mère de l’ami.', 'Lou dort chez son ami samedi.'],
      },
      debrief: [
        'Comprendre l’envie de Lou ne voulait pas dire céder.',
        'Alix a dit sa limite dans la même réponse.',
        'Lou a trouvé le moyen de lever le blocage, sans aide.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Quand l’autre vous oppose un refus',
        faire: ['Redire sa contrainte, puis demander si c’est juste.', 'Dire votre limite dans la même réponse.'],
        eviter: ['Dire « je comprends » puis céder aussitôt.', 'Répéter votre demande plus fort.'],
      },
      {
        situation: 'Quand la relation compte beaucoup',
        faire: ['Repérer si vous cédez par peur de l’abîmer.', 'Choisir ce que vous cédez, et pourquoi.'],
        eviter: ['Céder à tout pour garder le lien.', 'Taire votre limite pour éviter la dispute.'],
      },
      {
        situation: 'Pour comprendre l’autre',
        faire: ['Chercher ce qu’il veut, et pourquoi.', 'Demander : « Qu’est-ce qui compte pour vous ? »'],
        eviter: ['Jouer l’empathie pour obtenir quelque chose.', 'Supposer ce qu’il ressent sans le vérifier.'],
      },
      {
        situation: 'Face à la souffrance de l’autre',
        faire: ['Lui souhaiter du bien, avec chaleur.', 'Garder la distinction entre sa peine et la vôtre.'],
        eviter: ['Porter toute sa douleur.', 'Vous couper de lui pour vous protéger.'],
      },
    ],
  },
  diapos,
};
