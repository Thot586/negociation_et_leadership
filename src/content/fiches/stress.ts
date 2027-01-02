import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 2, socle commun : le stress. Repérer son état, puis redescendre ou se relancer.
 *
 * Niveaux de preuve et chiffres : recherche/11-sources-fiches-1-2.md (fiche 2).
 * La fenêtre de tolérance est présentée comme une carte, jamais comme une mesure.
 * La théorie polyvagale n'est citée que pour dire que le guide ne s'en sert pas.
 * Les avis de praticiens, niveau D, et les gestes les plus fragiles ne figurent que dans la version complète.
 */

const gestes: Geste[] = [
  {
    id: 'reperer',
    texte:
      'Chacun peut-il écouter et réfléchir avant de discuter des offres ? Une personne peut hausser la voix. Une autre peut se figer. La [[fenetre-de-tolerance|fenêtre de tolérance]] donne une image pour se repérer. Ce n’est pas une mesure.',
    court: 'Puis-je écouter et réfléchir avant de négocier ?',
    preuve: 'D',
    sources: ['nordanger-braarud-2014', 'arnsten-2009'],
  },
  {
    id: 'pause',
    texte:
      'Si l’émotion déborde, proposer une pause et préciser quand reprendre. Par exemple : « Faisons une pause. Reprenons à 16 h. » Sous un stress fort, la réflexion se dégrade.',
    court: 'Submergé : pause, avec l’heure de reprise.',
    preuve: 'D',
    sources: ['arnsten-2009'],
  },
  {
    id: 'relire',
    texte:
      '[[reevaluer|Relire la situation]] autrement : « Quelle autre explication est possible ? » Changer de lecture calme un peu l’émotion. Prendre du recul, comme un témoin extérieur, aide aussi.',
    court: 'Chercher une autre lecture de la situation.',
    preuve: 'A',
    sources: ['webb-2012'],
  },
  {
    id: 'prenom',
    texte:
      'Utiliser son propre prénom. « Camille, qu’est-ce que tu vas faire ? » Cela aide à prendre du recul avant une épreuve.',
    court: 'Se parler par son prénom.',
    preuve: 'B',
    sources: ['kross-2014'],
  },
  {
    id: 'respirer',
    texte:
      'Respirer lentement, en allongeant l’expiration. Sur plusieurs séances, la respiration lente réduit un peu le stress ressenti. L’avantage d’une expiration longue n’est pas prouvé.',
    court: 'Respirer lentement, expiration longue.',
    preuve: 'A',
    sources: ['fincham-2023', 'balban-2023', 'birdee-2023'],
  },
  {
    id: 'nommer',
    texte:
      'Nommer votre émotion, pour vous : « Je suis en colère. » En laboratoire, cela aide quand l’émotion est forte. Quand elle est faible, cela peut l’augmenter.',
    court: 'Émotion forte : la nommer pour soi.',
    preuve: 'C',
    sources: ['lieberman-2007', 'levy-gigi-2022'],
    vitesse: 'complet',
  },
  {
    id: 'excite',
    texte:
      'Avant de prendre la parole, vous dire : « Mon corps se prépare » ou « Je suis excité ». Le gain mesuré reste petit et incertain.',
    court: 'Avant de parler : « Mon corps se prépare. »',
    preuve: 'A',
    sources: ['bosshard-gomez-2024', 'brooks-2014'],
    vitesse: 'complet',
  },
  {
    id: 'repeter',
    texte:
      'S’entraîner plusieurs fois à voix haute, avant une rencontre difficile. Un entraînement complet réduit le trac. L’effet d’une seule répétition reste incertain.',
    court: 'S’entraîner à voix haute, plusieurs fois.',
    preuve: 'C',
    sources: ['saunders-1996'],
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
    titre: 'Le stress : repérer, redescendre, se relancer',
    puces: ['Socle commun de la négociation et du leadership.'],
    notes:
      'Cette fiche porte sur l’état dans lequel vous abordez un échange difficile. D’abord repérer cet état. Puis choisir un geste pour redescendre, ou pour vous relancer.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Submergé, la réflexion se dégrade',
    puces: ['Stress fort : réflexion dégradée.', 'Anxieux : offres plus basses, départ plus tôt.'],
    etapes: 2,
    notes:
      'La région du cerveau qui aide à réfléchir réagit fortement au stress. Même un stress modéré peut vite gêner son fonctionnement. C’est particulièrement vrai si la situation échappe à votre contrôle. En négociation, des étudiants rendus anxieux font des offres plus basses. Ils quittent la table plus tôt et gagnent moins.',
  },
  {
    id: 'carte',
    gabarit: 'schema',
    titre: 'Une carte pour se repérer',
    media: { type: 'illustration', ref: 'fenetre-tolerance' },
    notes:
      'La fenêtre de tolérance est une image venue de la clinique. Au milieu, la personne écoute et peut changer d’avis. Au-dessus, elle est trop agitée pour écouter. En dessous, elle peut se figer et ne plus répondre. Cette image aide à se repérer. Aucune étude ne la mesure. Elle ne sert jamais à juger quelqu’un.',
  },
  {
    id: 'gestes-moment',
    gabarit: 'liste',
    titre: 'Sur le moment',
    puces: [puce('reperer'), puce('pause'), puce('relire')],
    etapes: 3,
    notes:
      'Des cliniciens proposent d’évaluer vos états respectifs avant la discussion. Niveau D. Proposer une pause avec l’heure de reprise : niveau D aussi. Sans heure de retour, la pause peut être vécue comme un abandon. Relire la situation autrement calme un peu l’émotion. Une méta-analyse de 306 comparaisons l’appuie, niveau A.',
  },
  {
    id: 'gestes-soi',
    gabarit: 'liste',
    titre: 'Pour soi, avant ou pendant',
    puces: [puce('prenom'), puce('respirer'), puce('nommer')],
    etapes: 3,
    notes:
      'Se parler par son prénom aide à prendre du recul. Une même équipe a mené plusieurs expériences. Niveau B. Plusieurs séances de respiration lente réduisent légèrement le stress. Niveau A. Aucun essai ne présente un faible risque de biais. En laboratoire, nommer une émotion forte aide. Nommer une émotion faible peut gêner. Niveau C.',
  },
  {
    id: 'video-respirer',
    gabarit: 'video',
    titre: 'Respirer lentement, pas à pas',
    media: { type: 'video', ref: 'respirer' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. Avant une réunion difficile, Camille respire mal et hausse les épaules. Elle inspire par le nez puis reprend un peu d’air. Elle expire ensuite longuement par la bouche. Elle recommence deux fois. La tension disparaît, les épaules descendent. Sur plusieurs séances, la respiration lente réduit un peu le stress ressenti. Juste avant une conversation, l’effet n’a pas été mesuré. Cas fictif.',
  },
  {
    id: 'se-relancer',
    gabarit: 'liste',
    titre: 'Se relancer avant de parler',
    puces: [puce('excite'), puce('repeter')],
    etapes: 2,
    notes:
      'Avant une prise de parole, se dire que le corps se prépare. Une méta-analyse trouve un petit gain. Corrigé des études non publiées, il devient très petit. Un entraînement complet avec plusieurs répétitions à voix haute réduit le trac. L’effet d’une seule répétition avec un collègue reste incertain.',
  },
  {
    id: 'cas-garde',
    gabarit: 'cas',
    titre: 'La relève tendue',
    puces: [
      'Relève de 14 h : « Vous me laissez tout ! »',
      'Argumenter : la dispute s’envenime.',
      'Repérer, proposer une pause, reprendre à 14 h 30.',
      'Le vrai souci : une sortie mal préparée.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. À la relève de 14 h, Sacha crie. Tout le travail lui retombe dessus. Première version : Camille argumente, point par point. La dispute s’envenime devant l’équipe. Seconde version : Camille voit que Sacha est submergé. Camille propose une pause et une reprise à 14 h 30. À la reprise, Sacha explique son inquiétude. La sortie d’un patient a été mal préparée.',
  },
  {
    id: 'ecarte',
    gabarit: 'liste',
    titre: 'Des idées écartées',
    puces: ['Théorie polyvagale : experts en désaccord.', '« Cerveau reptilien » : image dépassée.', 'Juger quelqu’un « hors fenêtre ».'],
    etapes: 3,
    notes:
      'La théorie polyvagale est très citée dans les formations. En 2026, 39 spécialistes jugent ses principes non soutenus. Son auteur conteste cette évaluation. Le débat reste ouvert. Aucun geste de cette fiche n’en a besoin. L’image du cerveau reptilien est dépassée. Enfin, la fenêtre de tolérance ne sert pas à étiqueter une personne.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Repérer son état avant le fond.',
      'Pause avec heure de reprise.',
      'Chercher une autre lecture.',
      'Argumenter avec quelqu’un submergé.',
      'Répondre à chaud, par écrit.',
      'Promettre un effet garanti.',
    ],
    notes:
      'À faire : repérer votre état avant de parler du fond. Proposer une pause avec l’heure de reprise. Chercher une autre lecture de la situation. À éviter : argumenter avec quelqu’un de submergé. Répondre à chaud à un message écrit. Garantir le résultat d’un geste. Les effets mesurés restent faibles à modérés.',
  },
  {
    id: 'conclusion',
    gabarit: 'idee',
    titre: 'D’abord l’état, ensuite le fond',
    puces: ['Repérer.', 'Redescendre ou se relancer.', 'Puis parler du fond.'],
    etapes: 3,
    notes:
      'Un échange difficile commence par l’état des personnes. Repérer cet état. Choisir un geste pour redescendre ou pour se relancer. Parler du fond quand chacun peut réfléchir.',
  },
];

export const ficheStress: Fiche = {
  id: 'stress',
  titre: 'Le stress : repérer son état, redescendre ou se relancer',
  court: 'Le stress',
  volet: 'socle',
  phase: 'socle',
  essentiel: {
    idee: ['Quand vous êtes submergé, vous réfléchissez moins bien.', 'Repérez votre état, puis choisissez un geste avant de parler du fond.'],
    gestes,
  },
  illustrations: [
    {
      id: 'fenetre-tolerance',
      src: 'art/fenetre-tolerance.svg',
      alt: 'Trois bandes empilées. En haut, trop agité : la voix monte, le cœur bat vite. D’abord redescendre. Au milieu, prêt à réfléchir : le fond peut se discuter. En bas, éteint : se taire, se figer. D’abord se relancer.',
      legende: 'Nordanger et Braarud, 2014. Un modèle clinique, sans mesure.',
      conclusion: 'Le fond se discute au milieu.',
    },
  ],
  video: {
    id: 'respirer',
    src: 'videos/respirer.mp4',
    poster: 'videos/respirer.jpg',
    portrait: { src: 'videos/respirer-portrait.mp4', poster: 'videos/respirer-portrait.jpg' },
    title: 'Respirer lentement, avec une longue expiration',
    // Repères recalés sur tools/art/videos/respirer.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 5.5,
        label: 'Avant',
        title: 'Avant : un souffle court',
        lines: [
          'Il est 13 h 55. Camille encadre une équipe soignante.',
          'Camille a une réunion difficile à 14 h.',
          'Son souffle est court. Ses épaules montent.',
          'Des traits de tension entourent sa tête.',
        ],
      },
      {
        t: 16,
        label: 'Inspirer',
        title: 'Étape 1 : inspirer par le nez',
        lines: ['Camille inspire par le nez, sans forcer, en deux temps.', 'Le ventre se gonfle doucement.', 'La jauge d’air se remplit aux deux tiers.'],
      },
      {
        t: 27.8,
        label: 'Encore',
        title: 'Étape 2 : une petite inspiration en plus',
        lines: ['Camille ajoute une petite inspiration, par le nez.', 'La jauge d’air est pleine.', 'Deux inspirations : c’est le [[soupir-cyclique|soupir cyclique]].'],
      },
      {
        t: 40.1,
        label: 'Expirer',
        title: 'Étape 3 : expirer longtemps par la bouche',
        lines: ['Camille souffle lentement par la bouche, en six temps.', 'L’expiration dure plus longtemps que l’inspiration.', 'La jauge d’air se vide lentement.'],
      },
      {
        t: 53.5,
        label: 'Recommencer',
        title: 'Étape 4 : recommencer quelques minutes',
        lines: [
          'Camille recommence deux fois, à son rythme, sans forcer.',
          'Les traits de tension disparaissent. Les épaules descendent.',
          'Dans cet essai, chacun pratique 5 minutes par jour pendant 1 mois.',
          'En cas de crise de panique, ne forcez pas la respiration.',
        ],
      },
      {
        t: 74.9,
        label: 'Après',
        title: 'Après : un souffle plus lent',
        lines: [
          'À 14 h, Camille respire lentement. Ses épaules sont basses.',
          'Sur plusieurs séances, la respiration lente réduit un peu le stress ressenti.',
          'Juste avant une conversation, l’effet n’a pas été mesuré.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant un moment qui vous stresse : un appel, une réunion, un rendez-vous.',
    etapes: [
      'Noter son état en un mot. Par exemple, agité, disponible ou figé.',
      'Agité : une minute de respiration lente, avec une expiration longue.',
      'Se parler par son prénom, comme à un ami.',
    ],
    bilan: 'Votre état a-t-il changé avant d’entrer ?',
  },
  lecture: [
    {
      id: 'carte',
      titre: 'La fenêtre de tolérance, une carte pour se repérer',
      illustration: 'fenetre-tolerance',
      resume: 'Une personne peut écouter, s’agiter ou se figer. Peu d’études testent cette image.',
      lines: [
        'Des cliniciens utilisent une image : la [[fenetre-de-tolerance|fenêtre de tolérance]].',
        '**Au milieu : prêt à réfléchir**',
        'La personne écoute, compare les offres et peut changer d’avis.',
        'La négociation peut commencer.',
        '**Au-dessus : trop agité**',
        'La voix monte, les phrases se coupent, le cœur bat vite.',
        'Une pause peut aider la personne à retrouver son calme.',
        '**En dessous : éteint**',
        'La personne se tait, se fige ou décroche.',
        'Quelques pas peuvent l’aider à reprendre la discussion.',
        '**Les limites de cette image**',
        'Peu d’études testent cette fenêtre. Elle sert à se repérer. Elle ne mesure rien.',
        'Elle ne sert jamais à juger une personne.',
      ],
      sources: ['nordanger-braarud-2014'],
    },
    {
      id: 'pourquoi',
      titre: 'Ce que le stress change, d’après la recherche',
      resume: 'La réflexion se dégrade. En négociation, l’anxiété fait perdre.',
      lines: [
        '**La réflexion**',
        'Le [[cortex-prefrontal|cortex préfrontal]] se situe à l’avant du cerveau. Il aide à réfléchir et à s’adapter.',
        'C’est la région la plus sensible au stress.',
        'Même un stress modéré peut la gêner vite.',
        'Surtout quand la personne n’a pas de prise sur la situation.',
        'Ces mécanismes viennent surtout d’études chez l’animal.',
        '**La négociation**',
        'Dans 4 expériences, des musiques ou des films rendent des étudiants anxieux.',
        'Leurs premières offres sont plus basses.',
        'Ils quittent la négociation plus tôt.',
        'Ils gagnent moins.',
        'La confiance en soi réduit cet effet.',
        'Ces expériences se font en laboratoire, avec des étudiants d’une seule université.',
      ],
      sources: ['arnsten-2009', 'brooks-schweitzer-2011'],
    },
    {
      id: 'redescendre',
      titre: 'Redescendre : quatre gestes et leurs preuves',
      resume: 'Relire, se parler par son prénom, respirer lentement, nommer. Des effets petits à moyens.',
      lines: [
        '**Relire la situation**',
        '« Quelle autre explication est possible ? »',
        '« Comment le verrait un collègue que j’estime ? »',
        'Une [[meta-analyse]] réunit 306 comparaisons, en laboratoire.',
        'Changer de lecture calme l’émotion de façon petite à moyenne.',
        'Prendre du recul, comme un témoin extérieur, donne l’effet le plus net.',
        'Cacher son émotion sur le visage calme un peu.',
        'Chasser ses pensées ne calme pas.',
        '**Se parler par son prénom**',
        '« Camille, tu as déjà géré pire. Qu’est-ce que tu vas faire ? »',
        'Dans des expériences, des personnes préparent un discours de cette façon.',
        'Des observateurs jugent leur discours meilleur.',
        'Ils ressentent moins de détresse et ressassent moins après.',
        'Ces expériences viennent d’une même équipe.',
        '**Respirer lentement**',
        'Inspirer par le nez, puis expirer longtemps par la bouche.',
        'Une méta-analyse réunit 12 essais sur le stress.',
        'Plusieurs séances de respiration lente réduisent légèrement le stress ressenti.',
        'Aucun essai n’est à faible [[risque-de-biais|risque de biais]].',
        'Trop peu d’essais concernent les personnes présentant un trouble pour conclure.',
        'Un essai teste le [[soupir-cyclique|soupir cyclique]] : deux inspirations, puis une longue expiration.',
        'Un essai suit 108 personnes pendant 1 mois. Elles pratiquent 5 minutes par jour. L’humeur s’améliore davantage qu’avec la méditation, surtout avec le soupir cyclique.',
        'L’anxiété, elle, ne baisse pas plus qu’avec la méditation.',
        'Cet essai est exploratoire, déclaré après coup : niveau C.',
        'L’effet juste avant une conversation n’a pas été mesuré.',
        'En cas de crise de panique, ne forcez pas la respiration.',
      ],
      sources: ['webb-2012', 'kross-2014', 'fincham-2023', 'balban-2023', 'birdee-2023'],
    },
    {
      id: 'nommer',
      titre: 'Nommer son émotion : utile quand elle est forte',
      resume: 'Une étude d’imagerie et deux expériences : l’effet dépend de l’intensité.',
      lines: [
        'Dire pour soi : « Je suis en colère. » « J’ai peur de rater. »',
        'Dans une étude d’imagerie, des participants nomment l’émotion de visages photographiés.',
        'Une région du cerveau liée à la peur réagit moins.',
        'Cette étude ne mesure pas ce que ressentent les personnes.',
        'Deux expériences plus récentes réunissent 142 personnes.',
        'Devant des images très pénibles, nommer son émotion réduit la détresse.',
        'Devant des images peu pénibles, la détresse augmente.',
        'Nommer aide donc surtout quand l’émotion est forte.',
      ],
      sources: ['lieberman-2007', 'levy-gigi-2022'],
      vitesse: 'complet',
    },
    {
      id: 'se-relancer',
      titre: 'Se relancer avant une prise de parole',
      resume: 'Se dire que le corps se prépare, et s’entraîner. Des gains petits, à essayer.',
      lines: [
        '**« Mon corps se prépare »**',
        'Avant de parler en public, le cœur bat vite.',
        'Une idée : lire ce signal comme une préparation, pas comme un danger.',
        'Par exemple : « Mon cœur bat vite : mon corps se prépare. »',
        'Une méta-analyse regroupe 44 résultats d’essais. La plupart des participants sont de jeunes adultes, souvent étudiants.',
        'Elle trouve un petit gain de performance.',
        'Corrigé des études restées dans les tiroirs, le gain devient très petit.',
        'Une étude future pourrait ne trouver aucun effet.',
        'En 2025, une équipe refait une expérience sur le discours.',
        'Dire « je suis excité » fait se sentir plus excité.',
        'Le discours n’est pas mieux jugé qu’avec « je suis calme ».',
        '**S’entraîner à l’avance**',
        'L’[[inoculation-du-stress|entraînement au stress]] combine trois étapes.',
        'Comprendre ce qui va arriver.',
        'Apprendre des gestes pour faire face.',
        'S’exercer progressivement dans des conditions toujours plus proches du réel.',
        'Une méta-analyse de 37 études trouve moins d’anxiété et une meilleure performance.',
        'L’effet d’une seule répétition avec un collègue reste incertain.',
      ],
      sources: ['bosshard-gomez-2024', 'brooks-2014', 'poynter-2025', 'saunders-1996'],
      vitesse: 'complet',
    },
    {
      id: 'ecarte',
      titre: 'Des idées écartées',
      resume: 'Une théorie débattue, une image dépassée, et l’étiquetage des personnes.',
      lines: [
        '**La théorie polyvagale**',
        'Elle est très citée dans les formations sur le stress.',
        'En 2026, des experts contestent les preuves de ses grands principes. Leurs domaines couvrent le nerf vague, l’évolution et le comportement social.',
        'L’auteur répond que cette critique déforme sa théorie.',
        'Le débat reste ouvert.',
        'Aucun geste de cette fiche n’a besoin de cette théorie.',
        '**Le « cerveau reptilien »**',
        'Cette image d’un cerveau en trois étages est dépassée.',
        '**Étiqueter une personne**',
        '« Tu es hors de ta fenêtre » blesse et ne règle rien.',
        'Parler de soi aide davantage : « Je suis trop agité pour bien discuter. »',
      ],
      sources: ['grossman-2026', 'porges-2026', 'cesario-2020'],
      vitesse: 'complet',
    },
  ],
  exemples: [
    {
      id: 'releve',
      contexte: 'equipe-soignante',
      titre: 'La relève tendue',
      situation: [
        'Il est 14 h, c’est la relève dans un service de psychiatrie.',
        'Sacha, infirmier du matin, a eu deux admissions et une crise.',
        'Sacha crie : « Vous me laissez tout ! »',
        'Camille encadre l’équipe.',
      ],
      maladroit: {
        lines: [
          'Camille répond point par point.',
          '« Tout le monde a eu une matinée chargée. »',
          '« Et le dossier de la chambre 4 n’est pas rempli. »',
          'Sacha : « Évidemment, c’est encore moi le problème ! »',
        ],
        suite: ['La dispute continue devant l’équipe.', 'Une sortie de patient est oubliée.', 'Le patient attend son ordonnance jusqu’à 18 h.'],
      },
      reussi: {
        lines: [
          'Camille voit la voix qui monte et les mains qui tremblent.',
          'Camille dit : « Vous avez eu une matinée très lourde. »',
          '« Faisons une pause de 15 minutes. »',
          '« Reprenons à 14 h 30, tous les deux, au bureau. »',
          'À 14 h 30, Sacha est plus calme.',
          'Camille demande : « Qu’est-ce qui vous inquiète le plus ? »',
          'Sacha : « La sortie de M. Leroy. Rien n’est prêt. »',
        ],
        suite: ['Camille prépare l’ordonnance de sortie avec Sacha.', 'Le patient part à 16 h.'],
      },
      debrief: [
        'Argumenter avec une personne submergée a durci la dispute.',
        'Une heure de reprise était fixée. Sacha savait que la discussion reprendrait.',
        'Après la pause, le vrai souci est apparu : une sortie mal préparée.',
      ],
    },
    {
      id: 'courriel',
      contexte: 'startup',
      titre: 'Le courriel d’un investisseur',
      situation: [
        'Alex dirige une jeune entreprise.',
        'À 23 h, un investisseur écrit : « Vos chiffres ne sont pas sérieux. »',
        'Alex sent la colère monter.',
      ],
      maladroit: {
        lines: [
          'Alex répond tout de suite, en trois paragraphes.',
          '« Vous n’avez visiblement pas lu notre dossier. »',
          'Alex envoie à 23 h 20.',
        ],
        suite: ['L’investisseur ne répond plus.', 'Le rendez-vous de la semaine suivante est annulé.'],
      },
      reussi: {
        lines: [
          'Alex écrit une réponse, sans l’envoyer.',
          'Alex se dit : « Alex, tu es en colère. Tu relis demain. »',
          'Le lendemain matin, Alex relit le courriel de l’investisseur.',
          'Alex cherche une autre lecture : « Il manque peut-être une donnée. »',
          'Alex demande : « Quels chiffres vous posent question ? »',
          'L’investisseur : « Le coût d’acquisition des clients. »',
        ],
        suite: ['Alex envoie le détail du calcul.', 'Le rendez-vous est maintenu.'],
      },
      debrief: [
        'La réponse à chaud a fermé la porte.',
        'Se parler par son prénom a aidé Alex à prendre du recul.',
        'Relire le courriel autrement a fait apparaître une question précise.',
      ],
    },
    {
      id: 'vacances',
      contexte: 'famille',
      titre: 'Une dispute tard le soir',
      situation: [
        'Il est 23 h.',
        'Dom et Sam, un couple, parlent des vacances d’été.',
        'Chacun veut aller dans sa propre famille.',
        'Le ton monte.',
      ],
      maladroit: {
        lines: [
          'Dom : « Tu fais toujours passer ta famille d’abord. »',
          'Sam : « C’est faux, et tu le sais. »',
          'La dispute dure jusqu’à 1 h du matin.',
        ],
        suite: ['Rien n’est décidé.', 'Le lendemain, chacun boude.'],
      },
      reussi: {
        lines: [
          'Dom respire lentement.',
          'Dom dit : « Je suis trop fatigué pour bien en parler. »',
          '« Reprenons demain soir, à 19 h, après le dîner ? »',
          'Sam : « D’accord. »',
          'Le lendemain à 19 h, Dom demande « Que veux-tu pour cet été ? »',
          'Sam : « Voir ma grand-mère. Elle a 92 ans. »',
        ],
        suite: ['Ils partent une semaine chez la grand-mère de Sam.', 'Puis une semaine chez les parents de Dom.'],
      },
      debrief: [
        'La fatigue rendait la discussion stérile.',
        'Dom a parlé de son propre état, sans accuser Sam.',
        'L’heure de reprise a rendu la pause acceptable.',
        'Le lendemain, une question a fait apparaître ce qui comptait.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Quand vous montez en pression',
        faire: ['Le dire : « Je suis trop agité pour bien discuter. »', 'Respirer lentement, avec une longue expiration.'],
        eviter: ['Continuer le fond comme si de rien n’était.', 'Répondre à chaud, surtout par écrit.'],
      },
      {
        situation: 'Quand l’autre est submergé',
        faire: ['Proposer une pause, avec l’heure de reprise.', 'Reprendre à l’heure dite.'],
        eviter: ['Argumenter point par point.', 'Lui dire qu’il est « hors de sa fenêtre ».'],
      },
      {
        situation: 'Avant une prise de parole',
        faire: ['S’entraîner à voix haute, plusieurs fois.', 'Se dire : « Mon corps se prépare. »'],
        eviter: ['Compter sur une phrase pour effacer le trac.', 'Promettre aux autres un effet garanti.'],
      },
      {
        situation: 'Quand vous vous figez ou perdez le fil',
        faire: ['Si possible, proposer de reprendre la discussion plus tard.', 'Se lever, marcher, boire un verre d’eau : des repères de praticiens.'],
        eviter: ['Accepter une proposition pour en finir.', 'Prendre une décision importante dans cet état.'],
      },
    ],
  },
  diapos,
};
