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

export const vraiFaux: VraiFaux[] = [vraiFauxSocle];
