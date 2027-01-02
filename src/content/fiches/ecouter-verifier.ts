import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 3, socle commun : écouter et vérifier.
 * Fiche pilote : elle sert de modèle aux autres fiches.
 *
 * Niveaux de preuve et chiffres : recherche/10-sources-fiche-ecouter.md, qui prime sur la synthèse.
 * Les gestes sans vitesse figurent dans les deux versions. Les avis de praticiens, niveau D,
 * ne figurent que dans la version complète.
 *
 * Vidéo pas à pas du cas « Une nuit chargée » : tools/art/videos/ecouter_verifier.py, repères recalés sur ses scènes.
 * Illustrations : la boucle d'écoute sous les gestes ; les deux graphiques dans leur section de lecture
 * (`illustrations`, appelés par `illustration` de la section et par `media.ref` des diapositives).
 * Les textes ne répètent pas ce que disent ces dessins.
 */

const gestes: Geste[] = [
  {
    id: 'ecouter',
    texte: 'Écouter l’autre avec attention et chercher à le comprendre. En laboratoire, une personne bien écoutée se sent plus à l’aise. Elle réfléchit à son avis sans se braquer.',
    court: 'Écouter avec attention, chercher à comprendre.',
    preuve: 'B',
    sources: ['itzchakov-2024', 'itzchakov-2017'],
  },
  {
    id: 'questions-ouvertes',
    texte:
      'Poser des [[question-ouverte|questions ouvertes]] : l’autre répond avec ses mots. Pour certains [[praticien|praticiens]], « Pourquoi ? » sonne souvent comme un reproche. Ils préfèrent : « Qu’est-ce qui compte pour vous ? »',
    court: 'Questions ouvertes : « Qu’est-ce qui compte pour vous ? »',
    preuve: 'D',
    sources: ['lamb-2007', 'voss-raz-2016'],
    vitesse: 'complet',
  },
  {
    id: 'questions',
    texte:
      'Poser des questions à l’autre. Entre inconnus, la personne qui pose beaucoup de questions est mieux appréciée. Les [[question-de-suivi|questions de suivi]] semblent compter le plus.',
    court: 'Poser des questions, surtout de suivi.',
    preuve: 'B',
    sources: ['huang-2017', 'kluger-malloy-2019', 'yeomans-2019'],
  },
  {
    id: 'reformuler',
    texte:
      '[[reformuler|Reformuler]] : redire avec vos mots ce que l’autre a dit. Puis lui demander si c’est juste. Une étude interroge des étudiants. Avec cette écoute, l’autre se sent mieux compris. Un conseil ou un simple « je vois » l’aide moins. Demander si c’est juste est un conseil de praticiens.',
    court: 'Redire avec ses mots, puis : « C’est bien ça ? »',
    preuve: 'C',
    sources: ['weger-2014'],
  },
  {
    id: 'nommer-emotion',
    texte:
      'Nommer l’émotion que l’autre semble ressentir. Par exemple : « Ce changement a l’air de vous inquiéter. » Puis laisser l’autre confirmer ou corriger. Ce geste vient de [[praticien|praticiens]] : il reste à essayer.',
    court: 'Nommer l’émotion, puis laisser l’autre corriger.',
    preuve: 'D',
    sources: ['voss-raz-2016'],
    vitesse: 'complet',
  },
  {
    id: 'faire-redire',
    texte:
      'Demander à l’autre de redire, avec ses mots, ce qui est convenu. Dire que vous vérifiez si votre explication était claire.',
    court: 'Faire redire ce qui est convenu, avec ses mots.',
    preuve: 'C',
    sources: ['talevski-2020'],
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Écouter et vérifier',
    puces: ['Socle commun de la négociation et du leadership.'],
    notes:
      'Cette fiche porte sur deux gestes liés. Le premier : écouter l’autre avec attention. Le second : vérifier ce que vous avez compris. Ces gestes servent pour négocier comme pour diriger.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Pourquoi écouter et vérifier',
    puces: ['Bien écouté, l’autre se braque moins.', 'Vérifier : malentendu corrigé avant la décision.'],
    etapes: 2,
    notes:
      'Une personne bien écoutée réfléchit à son avis sans se braquer. Des expériences le montrent, en laboratoire. Redire ce que vous avez compris laisse l’autre corriger. Le malentendu se règle avant la décision.',
  },
  {
    id: 'gestes-ecouter',
    gabarit: 'liste',
    titre: 'Écouter et questionner',
    puces: [puce('ecouter'), puce('questions-ouvertes'), puce('questions')],
    etapes: 3,
    notes:
      'Premier geste : écouter avec attention, pour comprendre. Les expériences en laboratoire lui donnent le niveau B. Deuxième geste : les questions ouvertes. C’est un avis de praticiens, niveau D. Certains jugent « pourquoi ? » accusateur. Troisième geste : poser des questions, surtout de suivi. Entre inconnus, la personne qui questionne est mieux appréciée. Niveau B.',
  },
  {
    id: 'gestes-verifier',
    gabarit: 'liste',
    titre: 'Redire et vérifier',
    puces: [puce('reformuler'), puce('nommer-emotion'), puce('faire-redire')],
    etapes: 3,
    notes:
      'Reformuler : redire avec vos mots, puis demander si c’est juste. Une étude isolée l’appuie, niveau C. Nommer l’émotion de l’autre vient de praticiens. Ce geste reste à essayer, niveau D. Faire redire ce qui est convenu est bien étudié avec des patients. Pour un accord négocié, il reste une extension, niveau C.',
  },
  {
    id: 'boucle',
    gabarit: 'schema',
    titre: 'Redire, puis demander si c’est juste',
    media: { type: 'illustration', ref: 'boucle-ecoute' },
    notes:
      'La personne dit que les plannings changent tout le temps. La réponse redit le sens avec d’autres mots. Elle nomme aussi un ressenti : l’épuisement. Elle finit par une question. La personne confirme et précise : surtout le dimanche. Sans la question, ce détail restait caché.',
  },
  {
    id: 'cas-nuit',
    gabarit: 'cas',
    titre: 'Une nuit chargée',
    puces: [
      '« Je ne sais pas comment tenir cette nuit. »',
      'Réponse rassurante : silence, puis une chute à 3 h.',
      'Reformulation : le vrai souci, un patient précis.',
      'Plan redit : une erreur d’horaire corrigée.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Sacha travaille de nuit et dit son inquiétude à Camille. Première version : Camille rassure et part. Sacha se tait. À 3 h, un patient tombe. Sacha s’inquiétait justement pour ce patient. Seconde version : Camille reformule et demande si c’est juste. Sacha corrige : le souci est un patient précis. Une question de suivi mène à une aide concrète. En redisant le plan, Sacha fait apparaître une erreur d’horaire.',
  },
  {
    id: 'video-nuit',
    gabarit: 'video',
    titre: 'Une nuit chargée : écouter, puis vérifier',
    media: { type: 'video', ref: 'nuit-chargee' },
    notes:
      'La vidéo dure environ deux minutes et demie, sans son. Première version : Camille rassure sans s’arrêter, puis s’en va. Sacha se tait. Seconde version : Camille s’arrête, écoute, redit, puis demande si c’est juste. Sacha corrige : le souci est le patient de la chambre 12. Camille note sur le planning l’aide de Noa à 1 h 30. En redisant le plan, Sacha dit 2 h. Camille corrige, puis Sacha redit le bon plan. Cas fictif.',
  },
  {
    id: 'questions',
    gabarit: 'schema',
    titre: 'Poser des questions',
    puces: ['Observateurs extérieurs : pas d’effet.', 'Négociation : pas étudiée.'],
    media: { type: 'illustration', ref: 'questions-appreciation' },
    notes:
      'Des personnes ont lu ces conversations sans y participer. Elles n’apprécient pas plus la personne qui questionne. L’effet existe donc surtout pour celui qui reçoit les questions. Le rôle des questions de suivi vient d’observations. Une étude sur des rencontres rapides fait débat entre chercheurs. Aucune de ces études ne porte sur une négociation.',
  },
  {
    id: 'faire-redire',
    gabarit: 'schema',
    titre: 'Faire redire avec ses mots',
    puces: ['Études surtout des États-Unis et d’Iran.', 'Accord négocié : pas testé.'],
    media: { type: 'illustration', ref: 'teach-back-20-etudes' },
    notes:
      'Les soignants appellent cette méthode le teach-back. Les études viennent surtout des États-Unis et d’Iran. Beaucoup de patients ont une maladie chronique, comme le diabète. Dans une étude, l’effet a disparu après 2 semaines. Pour un accord négocié, ce geste n’a pas été testé.',
  },
  {
    id: 'ecoute-mesuree',
    gabarit: 'liste',
    titre: 'Être écouté : ce qui est mesuré',
    puces: [
      'Laboratoire : moins de défense, avis un peu nuancé.',
      'Travail : lien avec les résultats, cause non prouvée.',
      'Étudiants, une seule équipe, aucune comparaison de cultures.',
    ],
    etapes: 3,
    notes:
      'En laboratoire, des étudiants bien écoutés se sentent plus proches de l’écoutant. Ils comprennent mieux leur propre avis. Leur avis devient un peu moins tranché. Au travail, une méta-analyse réunit 122 articles. Se sentir écouté va avec de meilleurs résultats. Ce lien ne prouve pas la cause. Ces expériences viennent d’une seule équipe. Aucune ne compare plusieurs cultures.',
  },
  {
    id: 'praticiens',
    gabarit: 'liste',
    titre: 'Avis de praticiens',
    puces: ['Nommer l’émotion : à essayer.', '« Pourquoi ? » : praticiens en désaccord.', 'Écouter avant de proposer : un repère.'],
    etapes: 3,
    notes:
      'Ces conseils viennent de l’expérience. Aucune étude trouvée ne les teste seuls. Fisher, Ury et Patton conseillent de demander « pourquoi ? » Voss et Raz conseillent de l’éviter. Le modèle du FBI propose d’écouter avant de proposer. L’ordre de ses étapes n’a pas été testé. Sigles : FBI, police fédérale des États-Unis.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Redire l’essentiel, puis demander.',
      'Partir de la réponse de l’autre.',
      'Faire redire ce qui est convenu.',
      'Préparer sa réponse pendant l’écoute.',
      'Enchaîner les questions.',
      'Se contenter d’un « oui ».',
    ],
    notes:
      'À faire : redire l’essentiel en une phrase, puis demander si c’est juste. Partir de la réponse de l’autre pour la question suivante. Faire redire ce qui est convenu. À éviter : préparer sa réponse pendant que l’autre parle. Enchaîner les questions comme un interrogatoire. Croire qu’un « oui » montre ce que l’autre a compris.',
  },
  {
    id: 'conclusion',
    gabarit: 'idee',
    titre: 'Vérifier dans les deux sens',
    puces: ['Je redis ce que j’ai compris.', 'L’autre redit ce qui est convenu.'],
    etapes: 2,
    notes:
      'Deux vérifications se complètent. Vous redites ce que vous avez compris. L’autre redit ce qui est convenu. Chaque fois, l’autre peut corriger avant la décision.',
  },
];

export const ficheEcouterVerifier: Fiche = {
  id: 'ecouter-et-verifier',
  titre: 'Écouter et vérifier',
  court: 'Écouter et vérifier',
  volet: 'socle',
  phase: 'socle',
  essentiel: {
    idee: ['Une personne bien écoutée réfléchit sans se braquer.', 'Redire ce que vous avez compris permet à l’autre de corriger.'],
    gestes,
  },
  illustration: {
    id: 'boucle-ecoute',
    src: 'scenes/redire.webp',
    titre: 'Écouter, redire avec ses mots, vérifier',
    alt: 'Deux collègues parlent, assis à une petite table. Sacha, l’air fatigué, vient de parler. Camille se penche, ouvre la main et demande confirmation. Leurs regards se croisent.',
    echange: [
      { geste: 'Sacha raconte', mots: '« Les plannings changent tout le temps. »' },
      { geste: 'Camille redit avec ses mots, puis demande', mots: '« Si je comprends bien, les changements de dernière minute vous épuisent ? »' },
      { geste: 'Sacha confirme et précise', mots: '« Oui. Surtout le dimanche. »' },
    ],
    legende: 'Ce qui a été mal compris se corrige tout de suite. La phrase nomme aussi un ressenti, sous forme de question. Cas fictif.',
    conclusion: 'Redire avec ses mots, puis demander si c’est juste.',
  },
  illustrations: [
    {
      id: 'questions-appreciation',
      src: 'art/questions-appreciation.svg',
      alt: 'Graphique. Conversations écrites entre inconnus, 398 personnes. Avec 4 questions au maximum, la note d’appréciation atteint 5,31 sur 7. Avec au moins 9 questions, elle atteint 5,79.',
      legende: 'Huang et coll., 2017, étude 1.',
      conclusion: 'Un écart réel, mais modeste.',
    },
    {
      id: 'teach-back-20-etudes',
      src: 'art/teach-back-20-etudes.svg',
      alt: 'Vingt études évaluent la reformulation des consignes par les patients. Dix-neuf trouvent un bénéfice. Une seule ne trouve aucun bénéfice clair.',
      legende: 'Talevski et coll., 2020, revue de 20 études.',
      conclusion: 'Solide avec un patient, à essayer pour un accord.',
    },
  ],
  video: {
    id: 'nuit-chargee',
    src: 'videos/ecouter-verifier.mp4',
    poster: 'videos/ecouter-verifier.jpg',
    portrait: { src: 'videos/ecouter-verifier-portrait.mp4', poster: 'videos/ecouter-verifier-portrait.jpg' },
    title: 'Une nuit chargée : écouter, puis vérifier',
    // Repères recalés sur tools/art/videos/ecouter_verifier.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Version 1 : rassurer tout de suite',
        lines: [
          'Il est 20 h dans un service de médecine.',
          'Sacha commence sa nuit.',
          'Sacha dit à Camille : « Je ne sais pas comment tenir cette nuit. »',
          'Camille encadre l’équipe.',
          'Camille répond sans s’arrêter : « Ne vous inquiétez pas, ça va aller. »',
          'Puis Camille s’en va.',
          'Sacha se tait.',
          'Sacha pense au patient de la chambre 12.',
          'Ce vrai souci reste caché.',
        ],
      },
      {
        t: 28.3,
        label: 'Écouter',
        title: 'Étape 1 : écouter sans couper',
        lines: [
          'Même début : Sacha dit son inquiétude.',
          'Cette fois, Camille s’arrête et se tourne vers Sacha.',
          'Camille s’approche et écoute jusqu’au bout.',
          'Camille hoche la tête, sans couper la parole.',
        ],
      },
      {
        t: 40.3,
        label: 'Redire',
        title: 'Étape 2 : redire avec ses mots',
        lines: [
          'Camille se penche un peu vers Sacha.',
          'Camille redit avec ses mots.',
          '« Si je comprends bien, cette nuit vous paraît trop chargée. »',
        ],
      },
      {
        t: 52.9,
        label: 'Demander',
        title: 'Étape 3 : demander si c’est juste',
        lines: [
          'Camille tend la main ouverte vers Sacha.',
          'Camille demande : « C’est bien ça ? C’est le nombre de patients ? »',
          'Sacha réfléchit avant de répondre.',
        ],
      },
      {
        t: 62.7,
        label: 'Ajuster',
        title: 'Étape 4 : laisser l’autre corriger, puis ajuster',
        lines: [
          'Sacha corrige : « Pas vraiment. Le souci, c’est le patient de la chambre 12. »',
          'Sacha montre la porte de la chambre 12.',
          '« Il se lève seul la nuit. Il peut tomber. »',
          'Camille montre le planning de la nuit.',
          'Camille propose : « Noa peut venir vous aider à 1 h 30. »',
          'Sur le planning, Camille barre « libre ».',
          'Camille écrit : avec Sacha, chambre 12.',
          'Les épaules de Sacha se relâchent.',
        ],
      },
      {
        t: 99.2,
        label: 'Faire redire',
        title: 'Étape 5 : faire redire ce qui est convenu',
        lines: [
          'Camille demande : « Pour vérifier, vous pouvez me redire le plan ? »',
          'Sacha redit le plan avec ses mots.',
          '« Noa vient m’aider à 2 h, pour la chambre 12. »',
          'Sur le planning, 2 h est l’heure de la pause de Noa.',
          'Camille corrige l’heure.',
          '« Non, à 1 h 30, avant sa pause de 2 h. »',
          'Sacha redit le bon plan.',
          '« D’accord : Noa vient m’aider à 1 h 30, avant sa pause. »',
          'À 1 h 30, Noa et Sacha passent voir ce patient.',
        ],
      },
      {
        t: 145.1,
        label: 'Résumé',
        title: 'Écouter, puis vérifier',
        lines: [
          '1. Écouter sans couper.',
          '2. Redire avec ses mots.',
          '3. Demander si c’est juste.',
          '4. Laisser l’autre corriger, puis ajuster.',
          '5. Faire redire ce qui est convenu.',
          'Vous redites ce que vous avez compris.',
          'L’autre redit ce qui est convenu.',
          'Écouter : plusieurs études, niveau B.',
          'Redire, puis demander : une étude, niveau C.',
          'Faire redire : étudié avec des patients, niveau C pour un accord.',
          'Sacha, Camille et Noa sont des personnages fictifs.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Quand une personne vous explique un problème.',
    etapes: [
      'Poser une [[question-de-suivi|question de suivi]] sur ce qu’elle vient de dire.',
      'Redire avec ses mots ce qui a été compris.',
      'Demander : « C’est bien ça ? », puis la laisser corriger.',
    ],
    bilan: 'Qu’a-t-elle corrigé dans ce que vous aviez compris ?',
  },
  lecture: [
    {
      id: 'reformuler',
      titre: 'Reformuler en pratique',
      resume: 'Une phrase courte sur le sens, puis une question.',
      lines: [
        'Redire l’essentiel en une phrase.',
        'Garder les mots importants de l’autre.',
        'Finir par une question, pour laisser l’autre corriger.',
        '« Vous voulez dire que le délai pose problème ? »',
        '« Pour vous, le plus important, c’est la sécurité ? »',
        '« Deux choses vous gênent : le coût et le délai. »',
        '« C’est bien ça ? »',
        'Si l’autre corrige, le malentendu apparaît avant la décision.',
        'Redire la position de l’autre ne veut pas dire l’approuver.',
        'Dans un désaccord, reformuler d’abord, puis donner votre avis.',
      ],
      sources: ['weger-2014', 'itzchakov-2024'],
    },
    {
      id: 'faire-redire',
      titre: 'Faire redire ce qui est convenu',
      illustration: 'teach-back-20-etudes',
      resume: 'Une question sur la clarté de votre explication.',
      lines: [
        'Les soignants appellent cette méthode le [[teach-back]].',
        'Avec un patient : « Je veux vérifier que mon explication était claire. »',
        '« Comment allez-vous prendre ce traitement demain ? »',
        'Dans une équipe : « Pour vérifier le plan, vous pouvez me le redire ? »',
        'Écouter la réponse en entier.',
        'Compléter ce qui manque.',
        'Corriger ce qui est faux.',
        'Puis faire redire la partie corrigée.',
        'Un simple « oui » ne montre pas ce que l’autre a compris.',
      ],
      sources: ['talevski-2020'],
    },
    {
      id: 'avant-de-proposer',
      titre: 'Écouter avant de proposer, un repère de la négociation de crise',
      resume: 'Un modèle de terrain en 5 étapes. L’ordre exact reste un avis.',
      lines: [
        'Le [[fbi|FBI]] utilise un modèle en 5 étapes.',
        '1. Écouter avec attention.',
        '2. Montrer de l’[[empathie]].',
        '3. Créer un lien de confiance.',
        '4. Influencer : proposer une issue.',
        '5. Obtenir un changement de comportement.',
        'Chaque étape s’appuie sur la précédente.',
        'Ce modèle vient de prises d’otages et de crises suicidaires.',
        'Pour une discussion ordinaire, il donne un repère : écouter d’abord, proposer ensuite.',
        'Aucune étude trouvée ne compare cet ordre à un autre.',
        'Ce modèle vient de praticiens : [[niveau-de-preuve]] D.',
        'L’idée d’un ordre obligatoire n’est pas prouvée.',
      ],
      sources: ['vecchi-2005'],
      vitesse: 'complet',
    },
    {
      id: 'recherche',
      titre: 'Ce que dit la recherche, et ses limites',
      illustration: 'questions-appreciation',
      resume: 'Des effets réels, mesurés chez des étudiants, des patients et des travailleurs.',
      lines: [
        '**Être bien écouté**',
        'Dans des expériences, des étudiants parlent d’un sujet de désaccord.',
        'L’écoute varie de très bonne à moyenne ou mauvaise. Les participants la découvrent en vidéo, puis en direct.',
        'Très bien écoutés, ils se sentent plus proches de cette personne.',
        'Ils comprennent mieux leur propre avis.',
        'Leur avis devient un peu moins tranché.',
        'Ces 8 expériences viennent d’une même équipe, en laboratoire.',
        'Aucune autre équipe n’a refait ces expériences, d’après les sources lues.',
        'Un vrai conflit, avec un enjeu, n’a pas été testé.',
        'Aucune de ces études ne compare plusieurs cultures.',
        '**Être écouté au travail**',
        'Une [[meta-analyse]] réunit 122 articles sur l’écoute au travail.',
        'Se sentir écouté va avec de meilleurs résultats au travail.',
        'Ce lien ne prouve pas que l’écoute en est la cause.',
        'Les mêmes personnes remplissent généralement les questionnaires. Cela peut exagérer les liens observés.',
        '**Poser des questions**',
        'Le rôle des [[question-de-suivi|questions de suivi]] vient d’observations.',
        'Aucune expérience ne l’a testé seul.',
        'Une étude sur des rencontres amoureuses rapides fait débat.',
        'D’autres chercheurs contestent son analyse.',
        'Les auteurs maintiennent leurs résultats.',
        'Aucune de ces études ne porte sur une négociation.',
        '**Faire redire avec ses mots**',
        'Les 20 études de la [[revue-systematique|revue]] viennent surtout des États-Unis et d’Iran.',
        'Beaucoup de patients ont une maladie chronique, comme le diabète.',
        'Dans une étude, les patients retiennent mieux sur le moment.',
        'Après 2 semaines, la différence a disparu.',
        'Pour un accord négocié, ce geste n’a pas été testé.',
      ],
      sources: [
        'itzchakov-2024',
        'itzchakov-2017',
        'kluger-2024',
        'huang-2017',
        'kluger-malloy-2019',
        'yeomans-2019',
        'talevski-2020',
      ],
    },
    {
      id: 'praticiens',
      titre: 'Ce qui reste un avis de praticiens',
      resume: 'Des conseils tirés de l’expérience, sans étude qui les teste seuls.',
      lines: [
        'Ces conseils viennent de [[praticien|praticiens]] de la négociation.',
        'Aucune étude trouvée ne les teste un par un.',
        'Leur [[niveau-de-preuve]] est D.',
        '**Nommer l’émotion de l’autre**',
        'Voss et Raz décrivent ce geste, venu de la [[negociation-de-crise]].',
        'L’autre reste seul juge de ce qu’il ressent.',
        '**Le mot « pourquoi »**',
        'Les praticiens ne sont pas d’accord entre eux.',
        'Fisher, Ury et Patton conseillent de se demander « pourquoi ? », à la place de l’autre.',
        'Ils conseillent de l’interroger directement sur ses besoins et ses craintes.',
        'Ils précisent : la question ne lui demande pas de se justifier.',
        'Voss et Raz conseillent de l’éviter, car elle sonne comme un reproche.',
        'Aucune étude ne compare ces deux façons de demander.',
        '**Les questions ouvertes**',
        'Pour des enfants victimes présumés, des [[audition|auditions]] suivent un protocole précis.',
        'Ce protocole entier améliore la qualité des témoignages.',
        'Il donne la priorité aux questions ouvertes. Leur part dans l’effet n’est pas isolée.',
        'En négociation, cet effet n’a pas été mesuré.',
        'Les chercheurs ne classent pas tous les questions de la même façon.',
        '**Écouter de façon mécanique**',
        'D’après des praticiens, une reformulation sans intérêt pour l’autre peut sonner mécanique.',
        'Ce point n’a pas été mesuré.',
      ],
      sources: ['voss-raz-2016', 'fisher-ury-patton-2011', 'lamb-2007', 'oxburgh-2010', 'kluger-itzchakov-2022'],
      vitesse: 'complet',
    },
  ],
  exemples: [
    {
      id: 'nuit-chargee',
      contexte: 'equipe-soignante',
      titre: 'Une nuit chargée dans le service',
      situation: [
        'Sacha travaille de nuit dans un service de médecine.',
        'À 20 h, Sacha parle à Camille, qui encadre l’équipe.',
        'Sacha dit : « Je ne sais pas comment tenir cette nuit. »',
      ],
      maladroit: {
        lines: ['Camille répond tout de suite : « Ça va aller. »', '« Vous avez déjà vu pire. »', 'Puis Camille part en réunion.'],
        suite: [
          'Sacha ne dit plus rien.',
          'À 3 h, un patient âgé se lève seul et tombe.',
          'Sacha s’inquiétait justement pour ce patient.',
        ],
      },
      reussi: {
        lines: [
          'Camille redit : « Cette nuit vous inquiète. »',
          '« C’est le nombre de patients ? »',
          'Sacha corrige : « Pas vraiment. »',
          '« C’est le patient de la chambre 12. »',
          '« Ce patient se lève seul la nuit. »',
          '« Il risque de tomber. »',
          'Camille demande : « Qu’est-ce qui vous aiderait pour ce patient ? »',
          'Sacha : « Quelqu’un avec moi pour le tour de nuit. »',
          'Camille : « Noa peut venir avant sa pause, à 1 h 30. »',
          'Camille : « Pour vérifier, vous pouvez redire le plan ? »',
          'Sacha : « Noa vient à 2 h. »',
          'Camille corrige : « À 1 h 30, avant sa pause. »',
        ],
        suite: ['À 1 h 30, Noa et Sacha passent ensemble voir ce patient.', 'La nuit se passe sans chute.'],
      },
      debrief: [
        'La phrase rassurante a fermé la discussion.',
        'En redisant, Camille a fait apparaître le vrai problème : un patient précis.',
        'La [[question-de-suivi|question de suivi]] a mené à une aide concrète.',
        'Faire redire le plan a corrigé une erreur d’horaire.',
      ],
    },
    {
      id: 'concert',
      contexte: 'famille',
      titre: 'Un concert dans une autre ville',
      situation: ['Lou a 16 ans.', 'Lou veut aller à un concert dans une autre ville.', 'Le concert finit à 23 h.', 'Alix, le parent de Lou, hésite.'],
      maladroit: {
        lines: [
          'Alix demande : « Pourquoi tu veux aller si loin ? »',
          'Lou répond : « Parce que ! »',
          '« Tout le monde y va. »',
          'Alix : « Ce n’est pas une raison. »',
          '« C’est non. »',
        ],
        suite: ['Lou claque la porte.', 'Le sujet revient chaque soir de la semaine.'],
      },
      reussi: {
        lines: [
          'Alix demande : « Qu’est-ce qui compte pour toi dans ce concert ? »',
          'Lou : « C’est mon groupe préféré. »',
          '« Et toute ma classe y va. »',
          'Alix redit : « Tu as peur de rater ce moment avec ta classe ? »',
          'Lou : « Oui. »',
          'Puis Lou demande : « Et toi, qu’est-ce qui t’inquiète ? »',
          'Alix : « Le retour en train, tard le soir. »',
          'Alix propose de venir chercher Lou à la gare, à minuit.',
          'Lou redit le plan : « Je t’écris en sortant. »',
          '« Tu m’attends à la gare. »',
        ],
        suite: ['Lou va au concert.', 'Le retour se passe comme prévu.'],
      },
      debrief: [
        '« Pourquoi ? » a été entendu comme un reproche.',
        'La [[question-ouverte|question ouverte]] a fait dire à Lou ce qui comptait.',
        'Alix a nommé une peur, sous forme de question.',
        'Lou a pu confirmer, puis poser à son tour une question.',
        'Chacun a dit son inquiétude avant de chercher une solution.',
      ],
    },
    {
      id: 'donnees-en-retard',
      contexte: 'recherche',
      titre: 'Des données qui n’arrivent pas',
      situation: [
        'Kim et Charlie dirigent 2 équipes de recherche, dans 2 pays.',
        'L’équipe de Charlie devait envoyer des données en mars.',
        'Fin avril, rien n’est arrivé.',
        'L’article commun prend du retard.',
      ],
      maladroit: {
        lines: [
          'Kim écrit un courriel : « Vous aviez promis les données pour mars. »',
          '« Le projet prend du retard à cause de votre équipe. »',
        ],
        suite: [
          'Charlie répond en listant les retards de l’équipe de Kim.',
          'Les courriels se durcissent pendant 2 semaines.',
          'Les données arrivent en juin.',
        ],
      },
      reussi: {
        lines: [
          'Kim appelle Charlie : « Les données de mars ne sont pas arrivées. »',
          '« Qu’est-ce qui se passe de votre côté ? »',
          'Charlie : « Le [[comite-ethique|comité d’éthique]] demande un contrôle de plus sur l’anonymat. »',
          'Kim demande : « Qu’est-ce qui prend le plus de temps ? »',
          'Charlie : « Relire chaque fichier à la main. »',
          '« Personne n’est disponible. »',
          'Kim redit : « Le contrôle est long. »',
          '« Et votre équipe manque de temps. »',
          '« C’est bien ça ? »',
          'Charlie : « Oui. »',
          '« Et je n’osais pas vous l’annoncer. »',
          'Kim propose un outil de son équipe, qui repère les noms.',
        ],
        suite: ['Le contrôle prend 3 jours au lieu de 3 semaines.', 'Les données arrivent le 10 mai.'],
      },
      debrief: [
        'Le reproche a poussé Charlie à se défendre.',
        'La [[question-ouverte|question ouverte]] a fait apparaître l’obstacle réel.',
        'La [[question-de-suivi|question de suivi]] a montré où se perdait le temps.',
        'Après la reformulation, Charlie a parlé de sa gêne.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Pendant que l’autre parle',
        faire: ['Écouter jusqu’à la fin de son idée.', 'Garder l’attention sur ce qu’il dit.'],
        eviter: ['Préparer sa réponse en même temps.', 'Couper pour corriger un détail.'],
      },
      {
        situation: 'Pour vérifier ce que vous avez compris',
        faire: ['Redire l’essentiel en une phrase, avec vos mots.', 'Finir par la question « C’est bien ça ? »'],
        eviter: ['Supposer que vous avez compris.', 'Redire chaque phrase, comme une machine : un risque supposé, non mesuré.'],
      },
      {
        situation: 'Pour poser une question',
        faire: ['Partir de ce que l’autre vient de dire.', 'Laisser l’autre répondre avec ses mots.'],
        eviter: ['Enchaîner les questions comme dans un interrogatoire.', 'Demander « pourquoi ? » sur un ton de reproche.'],
      },
      {
        situation: 'Quand l’autre montre une émotion',
        faire: ['Nommer ce que vous percevez, sous forme de question.', 'Laisser l’autre confirmer ou corriger.'],
        eviter: ['Dire à l’autre ce qu’il ressent.', 'Deviner une émotion à partir d’un seul geste du corps.'],
      },
      {
        situation: 'Quand vous n’êtes pas d’accord',
        faire: ['Reformuler la position de l’autre avant de donner la vôtre.'],
        eviter: ['Écouter seulement pour trouver la faille.', 'Faire semblant d’écouter pour placer son argument.'],
      },
      {
        situation: 'Avant de conclure',
        faire: ['Demander à l’autre de redire ce qui est convenu.', 'Compléter ce qui manque, puis faire redire.'],
        eviter: ['Se contenter d’un « oui » à la question « Vous avez compris ? »', 'Faire de la question un contrôle de connaissances.'],
      },
    ],
  },
  diapos,
};
