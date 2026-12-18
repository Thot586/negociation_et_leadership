import type { VraiFaux } from './types';

/**
 * Vrai ou faux en fin de partie. Les questions d'abord, les réponses ensuite.
 * Chaque réponse renvoie à la fiche qui traite le sujet, avec ses sources.
 */

export const vraiFauxSocle: VraiFaux = {
  id: 'vrai-faux-socle',
  volet: 'socle',
  phase: 'socle',
  titre: 'Vrai ou faux : le socle commun',
  court: 'Vrai ou faux',
  questions: [
    {
      id: 'ecoute',
      affirmation: 'Très bien écoutée, une personne tient un avis un peu moins tranché.',
      vrai: true,
      court: 'Vrai. Écouté, l’avis se nuance un peu.',
      explication: [
        'Huit expériences d’une même équipe le montrent, avec des étudiants.',
        'Le ressenti change nettement, l’avis beaucoup moins.',
      ],
      fiche: 'ecouter-et-verifier',
      sources: ['itzchakov-2024'],
    },
    {
      id: 'silence',
      affirmation: 'Se taire 3 secondes avant de répondre passe pour de l’intimidation.',
      vrai: false,
      court: 'Faux. Le silence aide les deux à trouver mieux.',
      explication: [
        'En simulation, ces silences vont avec de meilleurs accords pour les deux.',
        'Les données ne montrent pas que l’autre se sent intimidé.',
      ],
      fiche: 'posture-de-depart',
      sources: ['curhan-2022'],
    },
    {
      id: 'fenetre',
      affirmation: 'La fenêtre de tolérance se mesure avec un test.',
      vrai: false,
      court: 'Faux. Une carte clinique, sans mesure.',
      explication: ['C’est une image venue de la clinique.', 'Aucune étude ne la mesure. Elle aide à se repérer.'],
      fiche: 'stress',
      sources: ['nordanger-braarud-2014'],
    },
    {
      id: 'colere-autre',
      affirmation: 'Face à un adversaire en colère, les personnes concèdent souvent plus.',
      vrai: true,
      court: 'Vrai, sous conditions. La confiance baisse.',
      explication: [
        'Une méta-analyse de 64 études le confirme, en simulation.',
        'L’effet disparaît pour une personne pressée ou en position de force.',
        'La confiance, elle, baisse.',
      ],
      fiche: 'emotions',
      sources: ['sharma-2020', 'van-kleef-2004b'],
    },
    {
      id: 'chasser',
      affirmation: 'Chasser une émotion de ses pensées la calme.',
      vrai: false,
      court: 'Faux. Changer de regard aide, chasser non.',
      explication: [
        'En laboratoire, chasser ses pensées ne calme pas l’émotion.',
        'Se demander comment l’autre voit la situation la calme de façon moyenne.',
      ],
      fiche: 'emotions',
      sources: ['webb-2012'],
    },
    {
      id: 'mensonge',
      affirmation: 'En regardant quelqu’un parler, une personne attentive repère presque toujours un mensonge.',
      vrai: false,
      court: 'Faux. 54 bonnes réponses sur 100, le hasard en donne 50.',
      explication: [
        'Une méta-analyse réunit 206 travaux de recherche.',
        'Les personnes repèrent le vrai du faux 54 fois sur 100.',
        'Un geste n’a pas de sens fixe.',
      ],
      fiche: 'emotions',
      sources: ['bond-depaulo-2006'],
    },
    {
      id: 'souci-objectifs',
      affirmation: 'Se soucier de l’autre améliore l’accord, si vous tenez vos objectifs.',
      vrai: true,
      court: 'Vrai. Le souci de l’autre aide, objectifs tenus.',
      explication: ['Une méta-analyse de 28 études le montre.', 'Sans fermeté sur vos objectifs, le bénéfice disparaît.'],
      fiche: 'empathie-et-affirmation',
      sources: ['de-dreu-2000'],
    },
    {
      id: 'mon-corps',
      affirmation: 'Se dire « mon corps se prépare » garantit un meilleur discours.',
      vrai: false,
      court: 'Faux. Un petit gain, incertain.',
      explication: [
        'Une méta-analyse de 44 résultats d’essais trouve un petit gain.',
        'Corrigé des études restées dans les tiroirs, il devient très petit.',
      ],
      fiche: 'stress',
      sources: ['bosshard-gomez-2024'],
    },
    {
      id: 'comprendre',
      affirmation: 'Comprendre l’autre oblige à lui donner raison.',
      vrai: false,
      court: 'Faux. Comprendre, puis dire sa limite.',
      explication: ['Vous pouvez redire ce que vous avez compris.', 'Puis dire ce que vous ne pouvez pas accepter.'],
      fiche: 'empathie-et-affirmation',
      sources: ['mnookin-1996'],
    },
    {
      id: 'faire-redire',
      affirmation: 'Faire redire les consignes avec ses mots aide les patients.',
      vrai: true,
      court: 'Vrai. 19 études sur 20 trouvent un bénéfice.',
      explication: [
        'Une revue de 20 études sur des patients le montre.',
        'Pour un accord négocié, ce geste n’a pas été testé.',
      ],
      fiche: 'ecouter-et-verifier',
      sources: ['talevski-2020'],
    },
  ],
};

export const vraiFauxNegocier: VraiFaux = {
  id: 'vrai-faux-negocier',
  volet: 'negociation',
  phase: 'apres',
  titre: 'Vrai ou faux : négocier',
  court: 'Vrai ou faux',
  questions: [
    {
      id: 'but-ambitieux',
      affirmation: 'Un but ambitieux rapporte plus qu’un but facile.',
      vrai: true,
      court: 'Vrai. Il augmente votre part.',
      explication: [
        'Deux méta-analyses le montrent, dont une encore en prépublication.',
        'Il augmente votre part. Ce que les deux obtiennent ensemble ne change pas.',
      ],
      fiche: 'mon-etat-et-mon-but',
      sources: ['zetik-stuhlmacher-2002', 'hossiep-2020'],
    },
    {
      id: 'plan-faible',
      affirmation: 'Un plan sans accord, même faible, vaut toujours mieux qu’aucun plan.',
      vrai: false,
      court: 'Faux. Un plan faible fait demander moins.',
      explication: [
        'Dans des expériences, un plan faible fait demander moins qu’aucun plan.',
        'Il devient un point de départ bas. Partir de votre but corrige cet effet.',
      ],
      fiche: 'sans-accord-et-pouvoir',
      sources: ['schaerer-2015'],
    },
    {
      id: 'inverse',
      affirmation: 'En négociation, l’autre veut en général l’inverse de vous, sur tous les sujets.',
      vrai: false,
      court: 'Faux. Des points communs passent souvent inaperçus.',
      explication: [
        'Une méta-analyse de 32 expériences le montre.',
        'Les intérêts communs sont souvent manqués, et l’accord est moins bon pour les deux.',
      ],
      fiche: 'l-autre-et-ceux-qui-comptent',
      sources: ['thompson-hrebec-1996'],
    },
    {
      id: 'premiere-offre',
      affirmation: 'Faire la première offre donne en moyenne un avantage.',
      vrai: true,
      court: 'Vrai. À condition qu’elle ne soit pas extrême.',
      explication: [
        'Une méta-analyse de 90 études le confirme.',
        'Une offre trop ambitieuse augmente les ruptures.',
      ],
      fiche: 'agrandir-et-premiere-offre',
      sources: ['petrowsky-2025'],
    },
    {
      id: 'trois-offres',
      affirmation: 'Proposer trois offres en même temps vous fait passer pour indécis.',
      vrai: false,
      court: 'Faux. Elles semblent plus sincères et coopératives.',
      explication: [
        'Six expériences ont testé des offres de même valeur, présentées ensemble.',
        'L’autre les trouve plus sincères, et leur auteur passe pour plus coopératif.',
      ],
      fiche: 'ce-qui-peut-s-echanger',
      sources: ['leonardelli-2019'],
    },
    {
      id: 'expliquer',
      affirmation: 'Expliquer une décision défavorable la fait mieux accepter.',
      vrai: true,
      court: 'Vrai. Surtout quand la décision déplaît.',
      explication: [
        'Une méta-analyse de 54 échantillons le montre.',
        'L’explication rend la décision plus juste aux yeux de l’autre.',
      ],
      fiche: 'tenir-sous-pression',
      sources: ['shaw-2003'],
    },
    {
      id: 'ressenti',
      affirmation: 'Un an après une embauche, le ressenti compte plus que le salaire obtenu.',
      vrai: true,
      court: 'Vrai. Pour la satisfaction et l’envie de rester.',
      explication: [
        'Une enquête a suivi des salariés pendant un an.',
        'Le ressenti prédit leur satisfaction. Le salaire obtenu n’a pas d’effet visible.',
      ],
      fiche: 'un-engagement-clair',
      sources: ['curhan-2009'],
    },
    {
      id: 'pression',
      affirmation: 'Sous pression du temps, les accords sont meilleurs : chacun va à l’essentiel.',
      vrai: false,
      court: 'Faux. Pressé, chacun cherche moins d’options.',
      explication: [
        'Deux études le montrent : sous pression, les clichés comptent plus.',
        'Les accords sont moins bons pour les deux.',
      ],
      fiche: 'tenir-sous-pression',
      sources: ['de-dreu-2003'],
    },
    {
      id: 'mensonge',
      affirmation: 'Après un mensonge découvert, une excuse et une promesse suffisent à tout réparer.',
      vrai: false,
      court: 'Faux. La confiance ne revient pas en entier.',
      explication: [
        'Dans une expérience de 262 personnes, la confiance trompée ne revient jamais complètement.',
        'Même avec une promesse, des excuses et des actes fiables.',
        'C’est une seule expérience, en laboratoire.',
      ],
      fiche: 'honnetete-et-confiance',
      sources: ['schweitzer-2006'],
    },
    {
      id: 'debriefing',
      affirmation: 'Un débriefing améliore la performance.',
      vrai: true,
      court: 'Vrai. Environ 20 à 25 % en moyenne.',
      explication: [
        'Une méta-analyse de 46 échantillons le montre.',
        'L’effet est proche en équipe et seul, en médecine et ailleurs.',
        'Ces études portent sur des tâches de travail. En négociation, c’est une extension.',
      ],
      fiche: 'debriefer-et-reparer',
      sources: ['tannenbaum-2013'],
    },
  ],
};

export const vraiFaux: VraiFaux[] = [vraiFauxSocle, vraiFauxNegocier];
