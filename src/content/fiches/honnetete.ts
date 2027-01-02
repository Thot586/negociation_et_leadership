import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 12, négocier, pendant : honnêteté, confiance et filtre éthique.
 *
 * Sources ouvertes le 18 décembre 2026 (résumés) :
 * - Schweitzer, Hershey et Bradlow (2006) : une expérience, 262 personnes ; confiance rétablie après des actes peu fiables,
 *   jamais complètement après un mensonge ; la promesse accélère, moins après un mensonge ; l'excuse compte peu.
 * - Rogers et coll. (2017), PubMed : 2 études pilotes et 6 expériences sur le « paltering » ; article non rétracté d'après PubMed.
 * - Schweitzer et Croson (1999) : 2 études ; questions directes.
 * - Minson, VanEpps, Yip et Schweitzer (2018) : 4 études ; questions qui supposent un problème.
 * - Bond et DePaulo (2006) : 54 % de bonnes réponses pour repérer un mensonge.
 * Le test « suis-je prêt à ce qu'il dise non ? » vient de praticiens : D.
 */

const gestes: Geste[] = [
  {
    id: 'pas-mentir',
    texte:
      'Ne pas mentir, ni sur un fait, ni sur vos options. Dans une expérience, la confiance trompée n’est pas revenue en entier. Même avec une promesse et des actes fiables.',
    court: 'Ne pas mentir : la confiance revient mal.',
    preuve: 'C',
    sources: ['schweitzer-2006'],
  },
  {
    id: 'demi-verite',
    texte:
      'Éviter aussi les vérités qui trompent : dire vrai pour laisser croire faux. Elles rapportent un peu, mais augmentent les ruptures et abîment la réputation.',
    court: 'Pas de vérité qui trompe.',
    preuve: 'B',
    sources: ['rogers-2017'],
  },
  {
    id: 'je-ne-peux-pas-dire',
    texte:
      'Signaler toute impossibilité de répondre. « Je ne peux pas vous le dire. » Face à une question directe, une vérité trompeuse paraît particulièrement malhonnête.',
    court: '« Je ne peux pas le dire. » Aucune ruse.',
    preuve: 'C',
    sources: ['rogers-2017'],
  },
  {
    id: 'verifier',
    texte:
      'Vérifier les faits, sans deviner. Observer quelqu’un permet rarement de déceler un mensonge avec certitude. Le jugement est juste 54 fois sur 100.',
    court: 'Vérifier les faits, ne pas lire le visage.',
    preuve: 'A',
    sources: ['bond-depaulo-2006'],
  },
  {
    id: 'question-probleme',
    texte:
      'Pour obtenir une information gênante, poser une question qui suppose un problème. « Quels problèmes avez-vous eus avec ce matériel ? » Une question comme « Tout va bien ? » obtient moins. Si le problème est rare, la question rend son auteur moins sympathique.',
    court: '« Quels problèmes avez-vous eus ? »',
    preuve: 'B',
    sources: ['minson-2018'],
    vitesse: 'complet',
  },
  {
    id: 'test-non',
    texte:
      'Avant d’utiliser une tactique, deux questions. « L’accepterais-je contre moi ? » « L’autre reste-t-il libre de refuser ? » Une seule réponse négative : c’est une manipulation.',
    court: 'Le test : l’accepterais-je contre moi ?',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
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
    titre: 'Honnêteté, confiance et filtre éthique',
    puces: ['Négocier, à chaque étape.'],
    notes:
      'La manipulation est écartée, à chaque étape. Au-delà des questions morales, un mensonge peut coûter cher et longtemps.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Un mensonge coûte longtemps',
    puces: ['La confiance se répare après des actes peu fiables.', 'Après un mensonge, elle revient moins bien.'],
    etapes: 2,
    notes:
      'Une expérience auprès de 262 personnes examine la confiance. Après des actes peu fiables, des actes fiables la rétablissent. Mais quand un mensonge s’ajoutait, elle n’est pas revenue en entier. Même avec une promesse, des excuses, et des actes fiables ensuite.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'À chaque étape',
    puces: [puce('pas-mentir'), puce('demi-verite'), puce('je-ne-peux-pas-dire'), puce('verifier')],
    etapes: 4,
    notes:
      'Premier geste : ne pas mentir. Deuxième : éviter les vérités qui trompent. Huit études montrent un léger gain. Mais les ruptures augmentent et la réputation se dégrade. Troisième : si vous ne pouvez pas répondre, le dire. Quatrième : vérifier les faits, sans deviner. Repérer un mensonge en regardant quelqu’un donne 54 bonnes réponses sur 100.',
  },
  {
    id: 'confiance',
    gabarit: 'schema',
    titre: 'La confiance après une erreur, et après un mensonge',
    media: { type: 'illustration', ref: 'confiance-mensonge' },
    notes:
      'Le dessin compare deux histoires, de façon schématique. Après des actes peu fiables, des actes fiables font remonter la confiance. Après un mensonge supplémentaire, la confiance remonte sans retrouver le même niveau. Ces courbes illustrent la tendance observée dans une seule expérience en laboratoire. Elles ne donnent aucune mesure précise.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('question-probleme'), puce('test-non')],
    etapes: 2,
    notes:
      'Une question qui suppose un problème obtient plus d’informations gênantes. Quatre études le montrent. Mais si le problème est rare, la question rend parfois moins sympathique. Avant de choisir une tactique, se demander si elle paraît loyale. L’accepterais-je contre moi ?',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le retard caché',
    puces: [
      'Le prototype a un mois de retard.',
      'Taire le retard : le client l’apprend seul.',
      'Le dire tôt, avec un nouveau calendrier.',
      'Le client reste, et le dit à d’autres.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Sam sait que le prototype aura un mois de retard. Première version : Sam dit que tout va bien. Le client l’apprend par un technicien, et rompt le contrat. Cette fois, Sam prévient tôt, explique le problème et propose d’autres dates. Le client reste.',
  },
  {
    id: 'video-retard',
    gabarit: 'video',
    titre: 'Une mauvaise nouvelle, dite tôt, pas à pas',
    media: { type: 'video', ref: 'retard-cache' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, Sam cache un retard, et la clinique rompt le contrat. Puis quatre étapes. Prévenir tôt, sans attendre. Donner la cause. Proposer un plan daté. Tenir sa promesse. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Dire vrai, même quand c’est gênant.',
      '« Je ne peux pas le dire. »',
      'Vérifier les faits.',
      'Une vérité qui trompe.',
      'Lire le mensonge sur un visage.',
      'Une fausse urgence, des « oui » en série.',
    ],
    notes:
      'À faire : dire vrai, même quand c’est gênant. Dire « je ne peux pas le dire » quand c’est le cas. Vérifier les faits. À éviter : les vérités qui trompent. Croire lire le mensonge sur un visage. Les pressions comme une fausse urgence ou plusieurs petits « oui » pour piéger.',
  },
];

export const ficheHonnetete: Fiche = {
  id: 'honnetete-et-confiance',
  titre: 'Honnêteté, confiance et filtre éthique',
  court: 'Honnêteté',
  volet: 'negociation',
  phase: 'pendant',
  essentiel: {
    idee: ['Un mensonge coûte cher, et longtemps.', 'Vérifier les faits, sans deviner sur un visage.'],
    gestes,
  },
  illustration: {
    id: 'confiance-mensonge',
    src: 'art/confiance-mensonge.svg',
    alt: 'Schéma de deux courbes de confiance dans le temps. Des actes peu fiables font baisser la confiance. Des actes fiables lui rendent ensuite son niveau initial. Un mensonge supplémentaire la fait davantage baisser. Même après une promesse, elle ne retrouve pas son niveau initial. Les courbes montrent le sens de l’effet, pas des mesures.',
    legende: 'Schweitzer, Hershey et Bradlow, 2006 : une expérience, 262 personnes. Courbes schématiques.',
    conclusion: 'Après un mensonge, la confiance revient moins bien.',
  },
  histoire: {
    munich: 'Le départ promis vers Le Caire est une ruse. Les moyens manquent pour le réaliser.',
    cuba: 'Une assurance orale sur la Turquie, tenue secrète puis niée des années. Ce n’est pas un modèle.',
    sources: ['wolff-2002', 'bpb-2022', 'hershberg-1995'],
  },
  video: {
    id: 'retard-cache',
    src: 'videos/retard-cache.mp4',
    poster: 'videos/retard-cache.jpg',
    portrait: { src: 'videos/retard-cache-portrait.mp4', poster: 'videos/retard-cache-portrait.jpg' },
    title: 'Le retard caché : une mauvaise nouvelle, dite tôt',
    // Repères recalés sur tools/art/videos/retard_cache.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : « Tout avance comme prévu »',
        lines: [
          'Sam doit livrer un prototype à une clinique. Un composant manque : le prototype aura un mois de retard.',
          'La clinique appelle : « Tout va bien pour le prototype ? » Sam répond : « Tout avance comme prévu. »',
          'La clinique apprend le retard ailleurs. Elle rompt le contrat : « Impossible de vous croire maintenant. »',
        ],
      },
      {
        t: 25.6,
        label: 'Prévenir',
        title: 'Étape 1 : prévenir tôt, sans attendre',
        lines: [
          'Sam apprend le problème et prend aussitôt l’initiative d’appeler la clinique. « Bonjour. J’ai une mauvaise nouvelle. »',
          'La clinique l’apprend directement de Sam.',
        ],
      },
      {
        t: 39.5,
        label: 'La cause',
        title: 'Étape 2 : donner la cause',
        lines: [
          'Sam : « Un composant manque. Le prototype aura un mois de retard. »',
          'La clinique sait à quoi s’attendre.',
        ],
      },
      {
        t: 53.5,
        label: 'Un plan',
        title: 'Étape 3 : proposer un plan daté',
        lines: [
          'Sam envoie un nouveau calendrier. Semaine 1 : le composant arrive. Semaines 2 à 4 : montage et essais. Fin du mois : prototype livré.',
          'Sam ajoute un point avec la clinique chaque vendredi.',
        ],
      },
      {
        t: 68.9,
        label: 'Tenir',
        title: 'Étape 4 : tenir sa promesse',
        lines: ['Sam appelle la clinique chaque vendredi, quatre fois de suite.', 'La promesse tenue renforce la confiance.'],
      },
      {
        t: 80.1,
        label: 'Après',
        title: 'Après : la clinique reste',
        lines: [
          'La clinique : « Merci pour ces points chaque vendredi. »',
          'Elle garde le contrat, et recommande Sam à une autre clinique.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Quand une information vous gêne à donner.',
    etapes: [
      'Choisir : la dire, ou dire « Je ne peux pas le dire. »',
      'Vérifier qu’aucune phrase vraie ne trompe l’autre.',
      'Le test : accepteriez-vous ce procédé contre vous ?',
    ],
    bilan: 'Votre réponse tiendrait-elle si l’autre savait tout ?',
  },
  lecture: [
    {
      id: 'mensonge',
      titre: 'Ce que coûte un mensonge',
      resume: 'Après un mensonge, la confiance revient moins bien.',
      lines: [
        'Une expérience a suivi 262 étudiants dans un jeu d’argent répété.',
        'Leur partenaire les déçoit plusieurs fois.',
        'Après un simple manque de fiabilité, des actes fiables rétablissent la confiance.',
        'Quand il a aussi menti, elle n’est pas revenue en entier.',
        'Même après une promesse, des excuses, et une série d’actes fiables.',
        'Une promesse de changer accélère le début du retour.',
        'À la fin, la promesse ne fait plus de différence.',
        'Les excuses n’ont pas eu d’effet visible.',
        'Après un mensonge, la promesse aide moins.',
        'Une seule expérience, en laboratoire : à confirmer.',
      ],
      sources: ['schweitzer-2006'],
    },
    {
      id: 'demi-verite',
      titre: 'Les vérités qui trompent',
      resume: 'Courantes, rentables un moment, coûteuses ensuite.',
      lines: [
        'Dire uniquement des choses vraies, pour laisser croire une chose fausse.',
        'Par exemple : « Trois autres acheteurs ont visité » quand aucun n’a fait d’offre.',
        'Huit études montrent que c’est courant en négociation.',
        'Beaucoup de négociateurs préfèrent cela à un mensonge direct.',
        'Celui qui le fait pense : « J’ai dit vrai. » L’autre pense : « J’ai été trompé. »',
        'Le gain augmente un peu. Les ruptures augmentent aussi et la réputation se dégrade.',
        'Face à une question directe, c’est jugé particulièrement malhonnête.',
        'Signaler les questions auxquelles vous ne pouvez pas répondre. « Je ne peux pas vous le dire. »',
      ],
      sources: ['rogers-2017'],
    },
    {
      id: 'verifier',
      titre: 'Vérifier, sans deviner',
      resume: 'Le visage ne dit pas le mensonge. Les faits aident.',
      lines: [
        'En observant quelqu’un parler, le jugement est juste 54 fois sur 100.',
        'Le hasard donne 50. Ce résultat vient d’une méta-analyse de 206 travaux.',
        'Regarder le visage ou le corps ne suffit donc pas pour savoir.',
        '**Ce qui aide**',
        'Des questions précises, sur des faits qui se vérifient.',
        'Deux études montrent que les questions directes réduisent les silences trompeurs.',
        'Elles peuvent aussi pousser certains à mentir franchement : recouper reste utile.',
        'Une question qui suppose un problème obtient plus d’aveux gênants.',
        '« Quels problèmes avez-vous eus avec ce matériel ? »',
        'Si le problème est rare, la question rend son auteur moins sympathique.',
      ],
      sources: ['bond-depaulo-2006', 'schweitzer-croson-1999', 'minson-2018'],
    },
    {
      id: 'filtre',
      titre: 'Le filtre éthique, à chaque étape',
      resume: 'Deux questions avant toute tactique.',
      lines: [
        'La manipulation est écartée, même efficace.',
        'Avant une tactique, deux questions.',
        '« Accepterais-je qu’elle soit utilisée contre moi ? »',
        '« L’autre reste-t-il libre de refuser ? »',
        'Une tactique qui exige que l’autre l’ignore relève de la manipulation.',
        'Écarter la fausse urgence, le plan inventé et la colère simulée.',
        'Et la série de petits « oui » pour piéger l’autre vers un grand « oui ».',
        'La première question vient de Fisher, Ury et Patton.',
        'Pour eux, la déloyauté repose sur un déséquilibre. Son auteur espère que l’autre ignorera la tactique ou devra l’accepter.',
        'Ils proposent une autre question : serais-je gêné si tout était rendu public ?',
        'Ils écartent les mensonges et les menaces. Ils refusent aussi le jeu du gentil et du méchant.',
        'La seconde question est un choix de ce guide.',
        'Ce filtre est un choix de valeurs, sans mesure à l’appui.',
      ],
      sources: ['fisher-ury-patton-2011'],
    },
  ],
  exemples: [
    {
      id: 'retard',
      contexte: 'startup',
      titre: 'Le retard caché',
      situation: [
        'Sam doit livrer un prototype à une clinique dans un mois.',
        'Un composant manque : le prototype aura un mois de retard.',
        'La clinique appelle pour savoir si tout va bien.',
      ],
      maladroit: {
        lines: ['Sam : « Tout avance comme prévu. »', 'Sam espère rattraper le retard.'],
        suite: ['Un technicien de la clinique apprend le retard par le fournisseur.', 'La clinique rompt le contrat : « Impossible de vous croire maintenant. »'],
      },
      reussi: {
        lines: [
          'Sam : « J’ai une mauvaise nouvelle. Un composant manque, le prototype aura un mois de retard. »',
          '« Voici le nouveau calendrier. Je vous appelle chaque vendredi pour le point. »',
          'Sam appelle chaque vendredi.',
        ],
        suite: ['La clinique garde le contrat.', 'Elle recommande Sam à une autre clinique : « Ils disent les choses. »'],
      },
      debrief: [
        'Le mensonge semblait gagner du temps. Il a coûté la relation.',
        'Annoncer tôt, avec la cause et un plan, a gardé la confiance.',
        'La promesse d’un point chaque vendredi, tenue, l’a même renforcée.',
      ],
    },
    {
      id: 'traitement',
      contexte: 'patients',
      titre: 'Le traitement pas pris',
      situation: [
        'Un patient dit prendre son traitement chaque jour.',
        'Les résultats de sa prise de sang disent le contraire.',
        'Le psychiatre doit en parler.',
      ],
      maladroit: {
        lines: [
          'Le psychiatre : « Vous me mentez, votre prise de sang le prouve. »',
          'Le patient se ferme : « Vous ne me croyez jamais. »',
        ],
        suite: ['Le patient manque le rendez-vous suivant.'],
      },
      reussi: {
        lines: [
          'Le psychiatre : « La prise de sang montre peu de médicament. »',
          '« Qu’est-ce qui rend le traitement difficile à prendre, en ce moment ? »',
          'Le patient : « Il me fait dormir le matin. Alors je le saute quand je travaille. »',
          'Le patient propose de le prendre le soir. Le psychiatre est d’accord.',
        ],
        suite: ['Le patient reprend son traitement.', 'Il revient au rendez-vous suivant.'],
      },
      debrief: [
        'Accuser a fermé la discussion.',
        'Le fait, la prise de sang, a été dit sans jugement.',
        'La question visait la difficulté. Le patient a pu l’exprimer et choisir.',
      ],
    },
    {
      id: 'confidentiel',
      contexte: 'recherche',
      titre: 'L’information confidentielle',
      situation: [
        'Kim répond à un appel à projets avec un partenaire.',
        'Le partenaire demande « Votre laboratoire présente-t-il aussi un autre projet ici ? »',
        'C’est le cas, mais c’est confidentiel.',
      ],
      maladroit: {
        lines: [
          'Kim : « Toute l’équipe se concentre sur notre projet commun. »',
          'C’est vrai, mais cela laisse croire qu’il n’y a pas d’autre projet.',
        ],
        suite: ['Le partenaire découvre l’autre dépôt à la publication des résultats.', 'Il se sent trompé, et ne retravaille plus avec Kim.'],
      },
      reussi: {
        lines: [
          'Kim : « Je ne peux pas parler des autres dépôts du laboratoire. »',
          '« Ce que je peux dire : l’équipe tiendra ses engagements sur ce projet. »',
        ],
        suite: ['Le partenaire accepte cette limite.', 'La collaboration continue après les résultats.'],
      },
      debrief: [
        'La première réponse était vraie, mais trompeuse : elle a coûté la relation.',
        'Dire « je ne peux pas répondre » a été mieux accepté.',
        'La limite, posée honnêtement, a protégé la confiance.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Quand une vérité est gênante',
        faire: ['La dire tôt, avec la cause et un plan.'],
        eviter: ['La cacher en espérant rattraper.', 'Une phrase vraie qui laisse croire autre chose.'],
      },
      {
        situation: 'Quand vous ne pouvez pas répondre',
        faire: ['Dire : « Je ne peux pas vous le dire. »'],
        eviter: ['Inventer une réponse.'],
      },
      {
        situation: 'Quand vous doutez de l’autre',
        faire: ['Poser des questions précises.', 'Recouper les faits.'],
        eviter: ['Lire le mensonge sur son visage ou ses gestes.', 'Accuser sans vérifier.'],
      },
      {
        situation: 'Avant une tactique',
        faire: ['Faire le test : l’accepterais-je contre moi ?'],
        eviter: ['Une fausse urgence.', 'Une série de petits « oui » pour piéger.'],
      },
    ],
  },
  diapos,
};
