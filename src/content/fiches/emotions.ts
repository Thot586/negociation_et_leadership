import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 4, socle commun : les émotions. La sienne, et celle de l'autre.
 *
 * Niveaux de preuve et chiffres : recherche/12-sources-fiches-4-5.md (fiche 4).
 * Aucune lecture du corps ou du visage pour deviner l'émotion d'autrui : les faits cités portent
 * sur ce qui est dit, annoncé par écrit, ou mesuré chez soi.
 * Jouer la colère pour faire céder est écarté pour des raisons éthiques, avec ce qu'en disent les données.
 */

const gestes: Geste[] = [
  {
    id: 'nommer',
    texte:
      'Nommer votre émotion intérieurement. « Je sens de la colère. » En laboratoire, cela aide quand l’émotion est forte. Quand elle est faible, cela peut l’augmenter.',
    court: 'Émotion forte : la nommer pour soi.',
    preuve: 'C',
    sources: ['levy-gigi-2022', 'torre-lieberman-2018'],
  },
  {
    id: 'autre-regard',
    texte:
      'Quand la colère monte, regarder la scène comme un témoin extérieur. Ce recul calme l’émotion un peu, ou moyennement. C’est mesuré en laboratoire, sur des émotions variées.',
    court: 'Regarder la scène avec du recul, comme un témoin.',
    preuve: 'A',
    sources: ['webb-2012'],
  },
  {
    id: 'cacher',
    texte:
      'Si besoin, retenir l’expression de votre colère, un moment. Cela diminue un peu ses signes. Chasser le ressenti ou les pensées ne la calme pas.',
    court: 'Retenir l’expression, un moment : possible.',
    preuve: 'A',
    sources: ['webb-2012'],
  },
  {
    id: 'colere-autre',
    texte:
      'Face à la colère de l’autre, ne pas céder à l’intensité. Lui demander ce qui compte vraiment, et jusqu’où il peut aller. La colère laisse croire que l’autre a atteint sa limite. Elle pousse souvent à céder.',
    court: 'Colère de l’autre : demander sa vraie limite.',
    preuve: 'D',
    sources: ['van-kleef-2004a', 'sharma-2020'],
  },
  {
    id: 'pas-jouer',
    texte:
      'Ne pas jouer la colère pour faire céder l’autre. C’est le tromper. Une colère affichée abîme aussi la confiance. Chez des négociateurs asiatiques, elle fait même moins céder.',
    court: 'Ne pas jouer la colère : c’est tromper.',
    preuve: 'D',
    sources: ['campagna-2016', 'sharma-2020', 'adam-2010'],
  },
  {
    id: 'offre-ecrite',
    texte:
      'Anxieux avant une négociation ? Écrire votre première offre à l’avance. L’anxiété pousse à demander moins. Ce remède vient de [[praticien|praticiens]].',
    court: 'Anxieux : écrire sa première offre à l’avance.',
    preuve: 'D',
    sources: ['brooks-schweitzer-2011'],
    vitesse: 'complet',
  },
  {
    id: 'plusieurs-gestes',
    texte:
      'Garder plusieurs gestes en réserve et choisir selon la situation. Aucun geste ne convient partout.',
    court: 'Plusieurs gestes, choisis selon la situation.',
    preuve: 'C',
    sources: ['bonanno-burton-2013'],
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
    titre: 'Les émotions',
    puces: ['Socle commun de la négociation et du leadership.'],
    notes:
      'Cette fiche porte sur deux émotions : la vôtre et celle de l’autre. Une émotion donne une information. Son intensité ne dit pas qui a raison.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Une information, sans force de loi',
    puces: ['Mon émotion : la nommer, la relire.', 'Celle de l’autre : chercher ce qui compte.'],
    etapes: 2,
    notes:
      'Votre émotion vous renseigne sur ce qui compte pour vous. Vous pouvez la nommer et chercher une autre lecture. L’émotion de l’autre renseigne sur ce qui compte pour lui. Sa colère ne prouve rien. Il peut se tromper ou avoir encore une marge de négociation.',
  },
  {
    id: 'gestes-soi',
    gabarit: 'liste',
    titre: 'Ma propre émotion',
    puces: [puce('nommer'), puce('autre-regard'), puce('cacher')],
    etapes: 3,
    notes:
      'En laboratoire, nommer une émotion forte aide. Nommer une émotion faible peut gêner. Niveau C. Une méta-analyse regroupe des expériences de laboratoire. Observer la scène en témoin calme légèrement à modérément l’émotion. Niveau A. Retenir l’expression de sa colère la calme un peu. Chasser le ressenti ou les pensées ne marche pas. Même méta-analyse, niveau A.',
  },
  {
    id: 'calmer',
    gabarit: 'schema',
    titre: 'Ce qui calme une émotion',
    puces: ['Mesuré tout de suite, en laboratoire.'],
    media: { type: 'illustration', ref: 'calmer-emotion' },
    notes:
      'Une méta-analyse réunit 306 comparaisons, en laboratoire. Observer la scène en témoin a l’effet le plus net. Cet effet reste faible à modéré. Relire la situation a un effet petit à moyen. Retenir l’expression sur le visage a un petit effet. Chasser le ressenti ou les pensées n’a aucun effet. Des images ou des films provoquent ces émotions. Les chercheurs mesurent les effets immédiatement après.',
  },
  {
    id: 'gestes-autre',
    gabarit: 'liste',
    titre: 'La colère de l’autre',
    puces: [puce('colere-autre'), puce('pas-jouer')],
    etapes: 2,
    notes:
      'Dans les simulations, les adversaires en colère obtiennent davantage de concessions. Face à un adversaire content, les négociateurs cèdent moins. Les négociateurs croient que la colère révèle la limite de l’autre. Une méta-analyse regroupe 64 études sur les émotions négatives. Ses résultats vont dans le même sens. Elle montre aussi que la confiance baisse. Cette observation suggère de demander à l’autre sa vraie limite. Cet avis relève du niveau D. Jouer la colère est écarté : c’est tromper. La colère affichée abîme la confiance, et l’effet s’inverse chez certains négociateurs.',
  },
  {
    id: 'conditions',
    gabarit: 'liste',
    titre: 'La colère fait céder, sous conditions',
    puces: [
      'Gros efforts déjà faits : plus d’effet.',
      'Pressé ou en position de force : pas d’effet.',
      'Négociateurs asiatiques : effet inverse.',
    ],
    etapes: 3,
    notes:
      'L’effet de la colère a des limites. Il disparaît si l’autre a déjà fait de grosses concessions. La colère influence moins les personnes pressées ou en position de force. Dans trois études, la colère fait céder les Américains d’origine européenne. Les négociateurs asiatiques et américains d’origine asiatique étudiés cèdent alors moins. Sans colère, ils cèdent davantage. Une étude explique cet écart par les règles de conduite jugées acceptables.',
  },
  {
    id: 'cas-patient',
    gabarit: 'cas',
    titre: 'Le patient en colère',
    puces: [
      '« Je veux voir le médecin maintenant ! »',
      'Céder pour apaiser : un rendez-vous de trop.',
      'Nommer, demander ce qui compte.',
      'Le vrai souci : un résultat attendu.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Un patient crie à l’accueil. Il exige de voir le médecin immédiatement. Première version : l’infirmière cède pour l’apaiser. Un patient prévu attend une heure de plus. Seconde version : elle nomme ce qu’elle entend et demande ce qui compte. Le patient attend le résultat d’une prise de sang. Elle le lui obtient en dix minutes.',
  },
  {
    id: 'video-accueil',
    gabarit: 'video',
    titre: 'Le patient qui veut voir le médecin, pas à pas',
    media: { type: 'video', ref: 'patient-accueil' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. Camille cède au patient qui crie. Un patient avec rendez-vous attend 1 heure de plus. Puis quatre étapes. Camille respire et met un mot sur son émotion. Elle voit la situation du côté du patient. Elle demande ce qui compte vraiment : un résultat de prise de sang. Elle garde la limite et propose ce qui est possible. Le patient repart rassuré. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Nommer son émotion, pour soi.',
      'Demander ce qui compte vraiment.',
      'Écrire sa première offre.',
      'Céder parce que l’autre crie.',
      'Jouer la colère pour obtenir.',
      'Deviner l’émotion sur un visage.',
    ],
    notes:
      'À faire : nommer votre émotion, pour vous. Demander à l’autre ce qui compte vraiment. Écrire votre première offre avant de négocier, si vous êtes anxieux. À éviter : céder parce que l’autre crie. Jouer la colère pour obtenir quelque chose. Le visage et la posture donnent des indices. La recherche ne valide pas leur interprétation comme preuve d’une émotion précise.',
  },
  {
    id: 'conclusion',
    gabarit: 'idee',
    titre: 'L’intensité ne fait pas la limite',
    puces: ['Nommer.', 'Relire.', 'Demander ce qui compte.'],
    etapes: 3,
    notes:
      'Ni votre émotion ni celle de l’autre ne fixe la limite. Nommer l’émotion. Chercher une autre lecture. Demander ce qui compte vraiment.',
  },
];

export const ficheEmotions: Fiche = {
  id: 'emotions',
  titre: 'Les émotions',
  court: 'Les émotions',
  volet: 'socle',
  phase: 'socle',
  essentiel: {
    idee: ['Une émotion donne une information sur ce qui compte.', 'Son intensité ne révèle ni le bon droit ni la marge disponible.'],
    gestes,
  },
  illustrations: [
    {
      id: 'calmer-emotion',
      src: 'art/calmer-emotion.svg',
      alt: 'Graphique en barres, 306 comparaisons de laboratoire. Prendre du recul sur la situation : petit à moyen. Relire la situation : petit à moyen. Retenir l’expression : petit. Chasser le ressenti ou les pensées : aucun effet.',
      legende: 'Webb, Miles et Sheeran, 2012.',
      conclusion: 'Chasser une émotion ne la calme pas.',
    },
  ],
  video: {
    id: 'patient-accueil',
    src: 'videos/emotions-accueil.mp4',
    poster: 'videos/emotions-accueil.jpg',
    portrait: { src: 'videos/emotions-accueil-portrait.mp4', poster: 'videos/emotions-accueil-portrait.jpg' },
    title: 'Le patient qui veut voir le médecin',
    // Repères recalés sur tools/art/videos/emotions_accueil.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : céder à l’intensité',
        lines: [
          'Un patient sans rendez-vous crie à l’accueil. « Je veux voir le médecin maintenant ! »',
          'Camille, infirmière, gênée : « Bon, je vais voir ce que je peux faire. » Elle le fait passer avant les autres.',
          'Un patient prévu attend une heure de plus.',
        ],
      },
      {
        t: 27.5,
        label: 'Nommer',
        title: 'Étape 1 : mettre un mot sur son émotion',
        lines: ['Camille respire lentement. Elle se dit : « Je sens la pression monter. »'],
      },
      {
        t: 39.1,
        label: 'Son côté',
        title: 'Étape 2 : voir la situation de son côté',
        lines: ['Camille regarde la situation du côté du patient : « Vous êtes très inquiet. » Elle ne cède pas pour autant.'],
      },
      {
        t: 54.5,
        label: 'Le besoin',
        title: 'Étape 3 : demander ce qui compte vraiment',
        lines: [
          'Camille : « Qu’est-ce qui compte le plus pour vous, là, maintenant ? »',
          'Le patient : « Le résultat de ma prise de sang. Personne ne me rappelle. »',
        ],
      },
      {
        t: 73.8,
        label: 'La limite',
        title: 'Étape 4 : garder la limite, proposer',
        lines: ['Camille : « Le médecin consulte jusqu’à midi. Je peux vérifier si le résultat est arrivé. »'],
      },
      {
        t: 90.6,
        label: 'Après',
        title: 'Après : le patient repart rassuré',
        lines: [
          'Le résultat est arrivé, il est normal. Le médecin le confirme par écrit dans la journée. Le patient repart rassuré.',
          'Mettre un mot sur son émotion : des expériences, niveau C.',
          'Les praticiens conseillent de reconnaître son point de vue sans céder. Chercher ensuite son besoin. Niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'La prochaine fois qu’une émotion forte monte pendant une discussion.',
    etapes: [
      'Mettre un mot précis sur son émotion, pour soi.',
      'Regarder la scène avec du recul, comme un témoin extérieur.',
      'Si l’autre est en colère, lui demander où est sa vraie limite.',
    ],
    bilan: 'Le mot posé a-t-il changé votre façon de répondre ?',
  },
  lecture: [
    {
      id: 'ma-colere',
      titre: 'Quand la colère monte en vous',
      illustration: 'calmer-emotion',
      resume: 'Nommer, relire, retenir l’expression un moment : trois gestes et leurs preuves.',
      lines: [
        '**Nommer**',
        'Dire pour vous : « Je sens de la colère. » « Je suis vexé. »',
        'Deux expériences font nommer sa propre émotion.',
        'Devant des images très pénibles, la détresse baisse.',
        'Devant des images peu pénibles, elle augmente.',
        'D’autres études font nommer l’émotion montrée sur des images.',
        'Une région du cerveau liée à la peur réagit alors moins.',
        'Nommer calme à peu près autant que relire l’image.',
        'Les personnes pensent à tort que cela ne les aidera pas.',
        'Nommer diminue aussi le plaisir, devant des images agréables.',
        'Ces expériences utilisent des photos, pas de vrais conflits.',
        '**Relire la situation**',
        '« Comment un témoin extérieur verrait-il ce moment ? »',
        '« Quelle autre explication est possible ? »',
        'Une [[meta-analyse]] réunit 306 comparaisons, en laboratoire.',
        'Prendre ce recul calme l’émotion un peu, ou moyennement.',
        'Ces expériences portent sur des émotions variées. Aucune ne porte sur un vrai conflit.',
        'Relire la situation la calme de façon petite à moyenne.',
        '**Retenir l’expression**',
        'Cacher sa colère atténue un peu ses signes visibles sur le moment.',
        'Chasser le ressenti ou les pensées ne calme pas.',
        'Le coût dans la durée n’a pas été mesuré.',
        '**Choisir**',
        'Aucun geste ne convient à toutes les situations.',
        'Garder plusieurs gestes en réserve permet de choisir.',
      ],
      sources: ['levy-gigi-2022', 'lieberman-2007', 'lieberman-2011', 'torre-lieberman-2018', 'webb-2012', 'bonanno-burton-2013'],
    },
    {
      id: 'colere-autre',
      titre: 'Quand l’autre est en colère',
      resume: 'La colère fait souvent céder, sous conditions. La confiance, elle, baisse.',
      lines: [
        '**Ce que montrent les études**',
        'Dans des négociations sur ordinateur, l’adversaire est simulé.',
        'Ses émotions sont annoncées par écrit.',
        'Un adversaire en colère obtient davantage de concessions qu’un adversaire content.',
        'Les négociateurs croient connaître sa limite et réduisent leurs demandes.',
        'Une méta-analyse de 64 études, sur les émotions négatives, concorde.',
        'Elle montre aussi que la confiance baisse.',
        '**Les conditions**',
        'L’effet disparaît si l’autre a déjà fait de gros efforts.',
        'La colère de l’autre influence moins une personne pressée.',
        'Chez une personne en position de force, l’effet n’apparaît pas.',
        'Dans trois études, des négociateurs asiatiques ou d’origine asiatique font l’inverse.',
        'Ils cèdent moins face à la colère que face au calme.',
        'Une étude explique cet écart par les règles de conduite jugées acceptables.',
        '**Ce que la fiche en tire**',
        'La colère de l’autre vous renseigne sur ce qui compte pour lui.',
        'Elle ne vous dit pas sa vraie limite.',
        'D’où la question : « Qu’est-ce qui compte le plus pour vous ? »',
        'Cette question découle du mécanisme étudié : c’est un avis, niveau D.',
      ],
      sources: ['van-kleef-2004a', 'van-kleef-2004b', 'sharma-2020', 'adam-2010'],
    },
    {
      id: 'anxiete',
      titre: 'L’anxiété fait demander moins',
      resume: 'Des étudiants anxieux font de plus petites offres et partent plus tôt.',
      lines: [
        'Dans 4 expériences, des musiques ou des films rendent des étudiants anxieux.',
        'Leurs premières offres sont plus basses.',
        'Ils quittent la négociation plus tôt.',
        'Ils gagnent moins.',
        'La confiance en soi réduit cet effet.',
        'Des [[praticien|praticiens]] proposent d’écrire sa première offre à l’avance.',
        'Ce remède n’a pas été testé.',
      ],
      sources: ['brooks-schweitzer-2011'],
      vitesse: 'complet',
    },
    {
      id: 'ecarte',
      titre: 'Deux idées écartées',
      resume: 'Jouer la colère, et deviner l’émotion de l’autre sur son corps.',
      lines: [
        '**Jouer la colère**',
        'En simulation, la colère affichée fait souvent céder, sous conditions.',
        'La confiance baisse.',
        'Chez des négociateurs asiatiques et américains d’origine asiatique, elle fait moins céder.',
        'Feindre la colère est une manipulation : elle est écartée.',
        '**Lire l’émotion sur le corps**',
        'Un geste n’a pas de sens fixe.',
        'Des bras croisés peuvent dire le froid, la fatigue ou le confort.',
        'Pour connaître l’émotion de l’autre, une question vaut mieux qu’une supposition.',
        '« Vous avez l’air contrarié. Je me trompe ? »',
        'Même chose pour le mensonge.',
        'En regardant ou écoutant quelqu’un, chacun essaie de repérer les mensonges. Le jugement est juste 54 fois sur 100.',
        'Le hasard donne 50.',
      ],
      sources: ['sharma-2020', 'adam-2010', 'bond-depaulo-2006'],
    },
  ],
  exemples: [
    {
      id: 'patient',
      contexte: 'patients',
      titre: 'Le patient qui veut voir le médecin',
      situation: [
        'Un patient arrive à l’accueil d’une consultation.',
        'Il crie : « Je veux voir le médecin maintenant ! »',
        'Il n’a pas de rendez-vous.',
        'Camille, infirmière, est à l’accueil.',
      ],
      maladroit: {
        lines: [
          'Camille, gênée, dit : « Bon, je vais voir ce que je peux faire. »',
          'Elle fait passer le patient avant les autres.',
        ],
        suite: [
          'Un patient prévu attend une heure de plus.',
          'Le médecin n’avait rien à ajouter : le patient attendait un résultat.',
          'La semaine suivante, le même patient crie de nouveau.',
        ],
      },
      reussi: {
        lines: [
          'Camille respire lentement.',
          'Elle se dit : « Je sens la pression monter. »',
          'Puis elle dit : « Vous êtes très inquiet. »',
          '« Qu’est-ce qui compte le plus pour vous, là, maintenant ? »',
          'Le patient : « Le résultat de ma prise de sang. Personne ne me rappelle. »',
          'Camille : « Le médecin est en consultation jusqu’à midi. »',
          '« Je peux vérifier si le résultat est arrivé. »',
        ],
        suite: ['Le résultat est arrivé. Il est normal.', 'Le médecin le confirme par écrit dans la journée.', 'Le patient repart rassuré.'],
      },
      debrief: [
        'Céder à l’intensité a coûté une heure à un autre patient.',
        'Nommer sa propre émotion a aidé Camille à garder le cap.',
        'La question a fait apparaître le vrai besoin : un résultat.',
        'La limite est restée : le médecin consulte jusqu’à midi.',
      ],
    },
    {
      id: 'client',
      contexte: 'startup',
      titre: 'Un client qui hausse le ton',
      situation: [
        'Sam vend un logiciel pour une jeune entreprise.',
        'Un client appelle : « Votre logiciel a bloqué toute ma matinée ! »',
        '« Je veux trois mois gratuits, sinon j’arrête. »',
      ],
      maladroit: {
        lines: ['Sam veut garder le client.', 'Sam accepte tout de suite les trois mois gratuits.'],
        suite: ['Le client reste.', 'Deux autres clients apprennent le geste et le demandent aussi.', 'La trésorerie de l’entreprise souffre.'],
      },
      reussi: {
        lines: [
          'Sam : « Une matinée bloquée, c’est très pénible. »',
          '« Qu’est-ce qui compte le plus pour vous aujourd’hui ? »',
          'Le client : « Que ça ne recommence pas avant la clôture du mois. »',
          'Sam propose un technicien dédié jusqu’à la clôture.',
          'Puis un mois gratuit, pour la matinée perdue.',
        ],
        suite: ['Le client accepte.', 'Le problème est réglé en deux jours.'],
      },
      debrief: [
        'Devant la colère du client, Sam croyait n’avoir aucun choix.',
        'La question révèle la priorité du client. Il faut clôturer le mois.',
        'Le geste commercial est resté à la mesure du problème.',
      ],
    },
    {
      id: 'enfant',
      contexte: 'famille',
      titre: 'Un enfant qui crie',
      situation: ['Mia a 8 ans.', 'Il est 20 h, l’heure du coucher.', 'Mia crie : « Je ne veux pas dormir ! »', 'Alix, son parent, est à bout de forces.'],
      maladroit: {
        lines: ['Alix crie aussi. « Tu vas au lit, un point c’est tout ! »'],
        suite: ['Mia pleure pendant une demi-heure.', 'Alix s’en veut toute la soirée.'],
      },
      reussi: {
        lines: [
          'Alix se dit : « Je suis à bout. »',
          'Alix s’accroupit à côté de Mia.',
          'Alix : « Tu as l’air très en colère. »',
          '« Qu’est-ce qui ne va pas ? »',
          'Mia : « Je n’ai pas fini mon château de briques. »',
          'Alix : « Le coucher reste à 20 h. »',
          '« Demain matin, tu as dix minutes pour le finir. »',
        ],
        suite: ['Mia va se coucher, en grognant un peu.', 'Le lendemain, le château est fini avant l’école.'],
      },
      debrief: [
        'Répondre au cri par un cri a fait monter les deux colères.',
        'Nommer sa propre fatigue a aidé Alix à ne pas crier.',
        'La question a fait apparaître le vrai souci : un jeu pas fini.',
        'La règle du coucher est restée.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Quand votre colère monte',
        faire: ['Nommer l’émotion, pour vous.', 'Regarder la scène comme un témoin extérieur.'],
        eviter: ['Agir sur le coup.', 'Croire qu’il suffit de chasser vos pensées.'],
      },
      {
        situation: 'Quand l’autre est en colère',
        faire: ['Nommer ce que vous entendez, sous forme de question.', 'Demander ce qui compte vraiment.'],
        eviter: ['Céder parce que le ton monte.', 'Répondre au cri par un cri.'],
      },
      {
        situation: 'Pour obtenir quelque chose',
        faire: ['Dire ce qui compte pour vous, calmement.', 'Proposer une solution précise.'],
        eviter: ['Jouer la colère pour faire céder.', 'Menacer pour faire peur.'],
      },
      {
        situation: 'Pour connaître l’émotion de l’autre',
        faire: ['Poser la question : « Je me trompe ? »', 'Laisser l’autre confirmer ou corriger.'],
        eviter: ['Lire l’émotion sur son visage ou sa posture.', 'Dire à l’autre ce qu’il ressent.'],
      },
    ],
  },
  diapos,
};
