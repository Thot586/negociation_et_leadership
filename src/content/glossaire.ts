import type { Terme } from './types';

/**
 * Mots difficiles du guide. Dans un texte, `[[id]]` ou `[[id|mot affiché]]` surligne le mot,
 * affiche sa définition au survol et mène à son entrée.
 * Les définitions s'affichent aussi dans la bulle du survol : texte brut, sans [[lien]] ni **gras**.
 */
export const glossaire: Terme[] = [
  {
    id: 'simulation',
    mot: 'Simulation',
    definition: [
      'En recherche : une situation jouée, avec un enjeu inventé.',
      'Par exemple, une négociation entre étudiants, ou un soin d’urgence sur un mannequin.',
      'Ses résultats ne valent pas toujours dans la vraie vie.',
    ],
  },
  {
    id: 'septembre-noir',
    mot: 'Septembre noir',
    definition: [
      'Groupe armé palestinien.',
      'Il a mené la prise d’otages des Jeux de Munich, en 1972.',
    ],
  },
  {
    id: 'risque-de-biais',
    mot: 'Risque de biais',
    definition: [
      'Le risque qu’une étude se trompe à cause de sa façon de faire.',
      'Par exemple : des groupes mal comparés, ou des résultats mesurés par ceux qui savent qui a reçu quoi.',
    ],
  },
  {
    id: 'quarantaine',
    mot: 'Quarantaine navale',
    definition: [
      'En 1962 : des navires américains autour de Cuba arrêtent les livraisons d’armes.',
      'Kennedy choisit ce mot : un « blocus » aurait été un acte de guerre.',
    ],
  },
  {
    id: 'fatah',
    mot: 'Fatah',
    definition: [
      'Mouvement palestinien créé à la fin des années 1950.',
      'À cette époque, il menait aussi des actions armées.',
    ],
  },
  {
    id: 'essai-randomise',
    mot: 'Essai randomisé',
    definition: [
      'Une étude où le tirage au sort décide qui reçoit la méthode testée.',
      'C’est la façon la plus sûre de savoir si une méthode marche.',
    ],
  },
  {
    id: 'commando',
    mot: 'Commando',
    definition: [
      'Petit groupe armé qui mène une action rapide.',
      'Ici : les huit preneurs d’otages de Munich, en 1972.',
    ],
  },
  {
    id: 'affirmation-de-soi',
    mot: 'Affirmation de soi',
    definition: [
      'Dire ce que vous pensez et ce que vous voulez.',
      'Le dire clairement, sans agresser l’autre.',
      'Et sans vous effacer.',
    ],
  },
  {
    id: 'audition',
    mot: 'Audition',
    definition: ['Entretien mené par la police ou par un juge.', 'Il sert à recueillir un témoignage.'],
  },
  {
    id: 'compassion',
    mot: 'Compassion',
    definition: [
      'Souhaiter du bien à une personne qui souffre.',
      'Avec chaleur, sans porter toute sa douleur.',
    ],
  },
  {
    id: 'comite-ethique',
    mot: 'Comité d’éthique',
    definition: [
      'Groupe de personnes qui examine un projet de recherche avant son début.',
      'Il vérifie que la recherche protège les participants.',
    ],
  },
  {
    id: 'empathie',
    mot: 'Empathie',
    definition: ['Comprendre ce que l’autre vit et ressent.', 'Et lui montrer que vous le comprenez.'],
  },
  {
    id: 'fbi',
    mot: 'FBI',
    full: 'Federal Bureau of Investigation',
    definition: ['Police fédérale des États-Unis.'],
  },
  {
    id: 'meta-analyse',
    mot: 'Méta-analyse',
    definition: [
      'Étude qui réunit les résultats de beaucoup d’études sur une même question.',
      'Elle donne un résultat d’ensemble, plus solide qu’une étude seule.',
    ],
  },
  {
    id: 'negociation-de-crise',
    mot: 'Négociation de crise',
    definition: [
      'Dialogue de la police avec une personne en crise.',
      'Par exemple, une personne qui retient des otages.',
      'Ou une personne qui veut mettre fin à ses jours.',
    ],
  },
  {
    id: 'niveau-de-preuve',
    mot: 'Niveau de preuve',
    definition: [
      'Lettre qui dit si la recherche appuie un conseil.',
      'A : au moins une méta-analyse, ou une revue systématique d’essais.',
      'B : plusieurs études concordantes, ou une revue d’études d’observation.',
      'C : une étude isolée, des observations, ou un résultat étendu à une autre situation.',
      'D : avis de praticiens, principe, ou cas historique.',
    ],
  },
  {
    id: 'cortex-prefrontal',
    mot: 'Cortex préfrontal',
    definition: [
      'La partie du cerveau située derrière le front.',
      'Elle sert à réfléchir, à prévoir et à changer d’avis.',
      'Le stress la gêne vite.',
    ],
  },
  {
    id: 'fenetre-de-tolerance',
    mot: 'Fenêtre de tolérance',
    definition: [
      'Une image utilisée par des cliniciens.',
      'Dans la fenêtre, une personne peut réfléchir et écouter.',
      'Au-dessus, elle est trop agitée. En dessous, elle est éteinte.',
      'Elle aide à se repérer.',
      'Aucune étude ne la mesure.',
    ],
  },
  {
    id: 'inoculation-du-stress',
    mot: 'Entraînement au stress',
    full: 'inoculation du stress',
    definition: [
      'Un entraînement en trois étapes.',
      'Comprendre ce qui va arriver.',
      'Apprendre des gestes pour faire face.',
      'S’exercer peu à peu, dans des conditions proches du réel.',
    ],
  },
  {
    id: 'plan-si-alors',
    mot: 'Plan « si… alors… »',
    definition: [
      'Une réaction préparée à l’avance pour une situation précise.',
      'Par exemple : « Si l’autre dit non, alors je demande ce qui le gêne. »',
      'Le moment venu, la réaction vient plus facilement.',
    ],
  },
  {
    id: 'praticien',
    mot: 'Praticien',
    definition: [
      'Personne qui exerce un métier sur le terrain.',
      'Ici, un négociateur, un soignant ou un formateur.',
      'Ses conseils viennent de son expérience.',
      'Des études ne les ont pas toujours testés.',
    ],
  },
  {
    id: 'seuil',
    mot: 'Seuil',
    definition: [
      'Le résultat le plus bas que vous acceptez dans une négociation.',
      'En dessous, vous préférez ne pas conclure.',
      'Il se fixe avant la rencontre, par écrit.',
    ],
  },
  {
    id: 'solution-de-rechange',
    mot: 'Solution de rechange',
    full: '« BATNA » en anglais',
    definition: [
      'Ce que vous ferez si la négociation échoue.',
      'Par exemple : garder votre poste, ou chercher un autre partenaire.',
      'Plus elle est bonne, plus vous pouvez dire non.',
      'Fisher, Ury et Patton parlent de « meilleure solution de rechange ».',
    ],
  },
  {
    id: 'securite-psychologique',
    mot: 'Sécurité psychologique',
    definition: [
      'Dans une équipe, la confiance partagée de pouvoir parler sans être humilié.',
      'Dire un doute, une erreur, une idée.',
    ],
  },
  {
    id: 'entretien-motivationnel',
    mot: 'Entretien motivationnel',
    definition: [
      'Une façon de parler avec une personne qui hésite à changer.',
      'Le soignant cherche avec elle ses propres raisons de changer, sans la forcer.',
    ],
  },
  {
    id: 'desescalade',
    mot: 'Désescalade',
    definition: [
      'Des gestes et des paroles pour aider une personne agitée à se calmer.',
      'Sans contrainte physique, et sans médicament forcé.',
    ],
  },
  {
    id: 'correlation',
    mot: 'Corrélation',
    definition: [
      'Deux choses qui vont ensemble : quand l’une monte, l’autre monte aussi, ou baisse.',
      'Cela ne prouve pas que l’une cause l’autre.',
    ],
  },
  {
    id: 'tirage-au-sort',
    mot: 'Tirage au sort',
    definition: [
      'Dans une étude, le hasard décide qui reçoit la méthode testée et qui ne la reçoit pas.',
      'Les deux groupes se ressemblent au départ : la différence à la fin vient de la méthode.',
    ],
  },
  {
    id: 'fihavanana',
    mot: 'Fihavanana',
    definition: [
      'Un mot malgache pour le lien, la parenté et la solidarité entre les personnes.',
      'Il sert aussi à régler les conflits et à garder la paix.',
    ],
  },
  {
    id: 'contention',
    mot: 'Contention',
    definition: ['Attacher une personne agitée pour l’empêcher de se blesser ou de blesser les autres.', 'C’est une décision médicale, encadrée par la loi.'],
  },
  {
    id: 'consensus-experts',
    mot: 'Consensus d’experts',
    definition: ['Des spécialistes lisent les études et se mettent d’accord sur des conseils.', 'C’est un avis collectif. Ce n’est pas un essai.'],
  },
  {
    id: 'psychose',
    mot: 'Psychose',
    definition: ['Une maladie où la personne perd en partie le contact avec la réalité.', 'Elle peut entendre des voix, ou avoir des idées fausses dont elle est sûre.'],
  },
  {
    id: 'levee-de-fonds',
    mot: 'Levée de fonds',
    definition: ['Une jeune entreprise reçoit de l’argent d’investisseurs, en échange d’une part de l’entreprise.'],
  },
  {
    id: 'propagande',
    mot: 'Propagande',
    definition: ['Des messages répandus pour faire connaître une cause et gagner des partisans.'],
  },
  {
    id: 'blocus',
    mot: 'Blocus',
    definition: ['Fermer par la force l’accès à un pays, par la mer ou par la terre.', 'C’est un acte de guerre.'],
  },
  {
    id: 'saed',
    mot: 'SAED',
    definition: [
      'Une façon de transmettre une information urgente en quatre phrases.',
      'Situation, Antécédents, Évaluation, Demande.',
      'La Haute Autorité de santé la propose depuis 2014.',
    ],
  },
  {
    id: 'briefing',
    mot: 'Briefing',
    definition: [
      'Une courte réunion avant de commencer.',
      'Elle dit qui fait quoi, et ce qui peut mal tourner.',
    ],
  },
  {
    id: 'reevaluer',
    mot: 'Réévaluer',
    definition: [
      'Chercher une autre lecture d’une situation.',
      'Par exemple : « Il est en retard, peut-être qu’il a eu un souci. »',
      'Changer de lecture change un peu l’émotion.',
    ],
  },
  {
    id: 'prise-de-perspective',
    mot: 'Prise de perspective',
    definition: [
      'Comprendre ce qu’une autre personne pense et veut.',
      'Comme si vous deviez l’expliquer à sa place.',
    ],
  },
  {
    id: 'question-de-suivi',
    mot: 'Question de suivi',
    definition: [
      'Question qui part de ce que l’autre vient de dire.',
      'Exemple : « Et qu’est-ce qui s’est passé ensuite ? »',
    ],
  },
  {
    id: 'question-ouverte',
    mot: 'Question ouverte',
    definition: [
      'Question à laquelle l’autre répond avec ses mots.',
      'Exemple : « Qu’est-ce qui compte pour vous ? »',
      'Une question fermée appelle « oui » ou « non ».',
    ],
  },
  {
    id: 'reformuler',
    mot: 'Reformuler',
    definition: [
      'Redire avec vos mots ce que l’autre vient de dire.',
      'Le but : vérifier que vous avez bien compris.',
    ],
  },
  {
    id: 'revue-systematique',
    mot: 'Revue systématique',
    definition: [
      'Recherche de toutes les études publiées sur une question.',
      'Les auteurs suivent une méthode fixée à l’avance.',
      'Ils jugent aussi la qualité de chaque étude.',
    ],
  },
  {
    id: 'soupir-cyclique',
    mot: 'Soupir cyclique',
    definition: [
      'Une façon de respirer.',
      'Deux inspirations par le nez, la seconde plus courte.',
      'Puis une longue expiration par la bouche.',
    ],
  },
  {
    id: 'teach-back',
    mot: 'Teach-back',
    full: 'mot anglais',
    definition: [
      'Le patient redit avec ses mots ce qu’il a compris.',
      'Le soignant vérifie ainsi que son explication était claire.',
      'C’est une méthode d’éducation des patients.',
    ],
  },
];
